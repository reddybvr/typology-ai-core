"""CSV loader for evaluation/golden/v1/golden_v1.csv rows (spec §4.7).

Enforces guardrail #6 / spec criterion 5 (no ground-truth leakage): the
pipeline-facing loader returns only the allowlisted input columns.
"""

import csv
import hashlib
from datetime import UTC, datetime
from pathlib import Path

from pydantic import ValidationError

from evaluation.harness.golden_schema import INPUT_COLUMNS, GoldenRow

# Column order required by spec Part 4.2 (AC 1).
EXPECTED_COLUMNS: tuple[str, ...] = (
    "alert_id",
    "alert_type",
    "evidence_status",
    "screening_status",
    "match_score",
    "match_type",
    "list_name",
    "pattern_signal",
    "risk_score",
    "memo_text",
    "expected_disposition",
    "expected_reason",
    "expected_flags",
    "rule_tested",
    "notes",
    "ruleset_version",
    "dataset_version",
    "label_status",
)

_INT_FIELDS = {"rule_tested"}
_FLOAT_FIELDS = {"match_score", "risk_score"}
_BLANK_AS_NONE_FIELDS = {"match_type", "list_name", "memo_text"} | _FLOAT_FIELDS


def _coerce_raw_row(raw: dict[str, str]) -> dict[str, object]:
    row: dict[str, object] = dict(raw)
    for field in _BLANK_AS_NONE_FIELDS:
        if row[field] == "":
            row[field] = None
    for field in _FLOAT_FIELDS:
        if row[field] is not None:
            row[field] = float(row[field])  # type: ignore[arg-type]
    for field in _INT_FIELDS:
        row[field] = int(row[field])  # type: ignore[arg-type]
    return row


def load_golden_rows(path: Path) -> list[GoldenRow]:
    """Parse and validate every row of a golden CSV file, labels included."""
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return [GoldenRow(**_coerce_raw_row(raw)) for raw in reader]


def load_pipeline_inputs(path: Path) -> list[dict[str, object]]:
    """Return only the allowlisted input columns for each row (spec criterion 5).

    Label columns never reach the returned dicts; see
    tests/unit/test_loader.py for the leakage-prevention proof.
    """
    return [row.model_dump(include=set(INPUT_COLUMNS)) for row in load_golden_rows(path)]


def check_header_exact(path: Path) -> None:
    """AC 1: the file's header matches EXPECTED_COLUMNS exactly, in order."""
    with path.open(newline="", encoding="utf-8") as handle:
        header = next(csv.reader(handle))
    if tuple(header) != EXPECTED_COLUMNS:
        raise ValueError(f"header mismatch: expected {EXPECTED_COLUMNS}, got {tuple(header)}")


def check_unique_alert_ids(rows: list[GoldenRow]) -> None:
    """AC 2 (uniqueness half): no two rows share an alert_id."""
    seen: set[str] = set()
    for row in rows:
        if row.alert_id in seen:
            raise ValueError(f"duplicate alert_id: {row.alert_id}")
        seen.add(row.alert_id)


def check_row_count(rows: list[GoldenRow], expected: int = 20) -> None:
    """AC 2 (count half): the file has exactly `expected` data rows."""
    if len(rows) != expected:
        raise ValueError(f"expected {expected} rows, got {len(rows)}")


def coverage_report(rows: list[GoldenRow]) -> dict[str, int]:
    """AC 4 (rule and fail-safe clauses only; see spec Part 4.4/4.5).

    Does not cover AC 4's "boundary value" clause: Part 4.4 doesn't list a
    discrete set of boundary values to check against, and hard-coding one
    would mean inventing a checklist the spec doesn't give verbatim.
    """
    report = {f"rule_{n}": 0 for n in range(1, 7)}
    report.update(
        {
            "blocked_source": 0,
            "empty_step": 0,
            "screening_failed": 0,
            "unknown_alert_type": 0,
        }
    )
    for row in rows:
        report[f"rule_{row.rule_tested}"] += 1
        if row.evidence_status == "blocked_source":
            report["blocked_source"] += 1
        if row.evidence_status == "empty_step":
            report["empty_step"] += 1
        if row.screening_status == "failed":
            report["screening_failed"] += 1
        if row.alert_type == "UNKNOWN_TEST_TYPE":
            report["unknown_alert_type"] += 1
    return report


def run_validator(path: Path) -> dict[str, object]:
    """Run every check above against `path` and summarize the result.

    Never raises: a check failure is recorded in the returned dict's
    `checks`/`pass` fields instead, per spec Part 3 (Observability) --
    run timestamp, dataset_version, ruleset_version, SHA-256, row count,
    coverage counts and pass/fail.
    """
    run_timestamp = datetime.now(UTC).isoformat()
    sha256 = hashlib.sha256(path.read_bytes()).hexdigest()
    checks: dict[str, str] = {}

    try:
        check_header_exact(path)
        checks["header_exact"] = "pass"
    except ValueError as exc:
        checks["header_exact"] = f"fail: {exc}"

    try:
        rows = load_golden_rows(path)
    except ValidationError as exc:
        return {
            "run_timestamp": run_timestamp,
            "sha256": sha256,
            "dataset_version": None,
            "ruleset_version": None,
            "row_count": 0,
            "coverage": {},
            "checks": {**checks, "load_golden_rows": f"fail: {exc}"},
            "pass": False,
        }
    checks["load_golden_rows"] = "pass"

    try:
        check_row_count(rows)
        checks["row_count"] = "pass"
    except ValueError as exc:
        checks["row_count"] = f"fail: {exc}"

    try:
        check_unique_alert_ids(rows)
        checks["unique_alert_ids"] = "pass"
    except ValueError as exc:
        checks["unique_alert_ids"] = f"fail: {exc}"

    coverage = coverage_report(rows)
    rule_ok = all(coverage[f"rule_{n}"] >= 2 for n in range(1, 7))
    checks["rule_coverage"] = "pass" if rule_ok else "fail: a rule has fewer than 2 alerts"
    fail_safe_ok = all(
        coverage[path_name] >= 1
        for path_name in ("blocked_source", "empty_step", "screening_failed", "unknown_alert_type")
    )
    checks["fail_safe_coverage"] = (
        "pass" if fail_safe_ok else "fail: a fail-safe path has no covering alert"
    )

    dataset_versions = {row.dataset_version for row in rows}
    ruleset_versions = {row.ruleset_version for row in rows}

    return {
        "run_timestamp": run_timestamp,
        "sha256": sha256,
        "dataset_version": next(iter(dataset_versions)) if len(dataset_versions) == 1 else None,
        "ruleset_version": next(iter(ruleset_versions)) if len(ruleset_versions) == 1 else None,
        "row_count": len(rows),
        "coverage": coverage,
        "checks": checks,
        "pass": all(status.startswith("pass") for status in checks.values()),
    }


def write_validator_evidence(result: dict[str, object], output_path: Path) -> Path:
    """Write a run_validator() result to a markdown evidence file (spec Part 3)."""
    lines = [
        "# P1-M1-S01 — Validator Run Evidence",
        "",
        f"**Run timestamp:** {result['run_timestamp']}",
        f"**dataset_version:** {result['dataset_version']}",
        f"**ruleset_version:** {result['ruleset_version']}",
        f"**SHA-256 (golden_v1.csv):** {result['sha256']}",
        f"**Row count:** {result['row_count']}",
        f"**Overall result:** {'PASS' if result['pass'] else 'FAIL'}",
        "",
        "## Checks",
        "",
    ]
    checks = result["checks"]
    assert isinstance(checks, dict)
    for name, status in checks.items():
        lines.append(f"- `{name}`: {status}")
    lines.extend(["", "## Coverage counts", ""])
    coverage = result["coverage"]
    assert isinstance(coverage, dict)
    for name, count in coverage.items():
        lines.append(f"- `{name}`: {count}")
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return output_path
