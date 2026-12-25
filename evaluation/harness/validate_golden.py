"""CSV loader for evaluation/golden/v1/golden_v1.csv rows (spec §4.7).

Enforces guardrail #6 / spec criterion 5 (no ground-truth leakage): the
pipeline-facing loader returns only the allowlisted input columns.
"""

import csv
from pathlib import Path

from evaluation.harness.golden_schema import INPUT_COLUMNS, GoldenRow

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
