"""Verification of the real evaluation/golden/v1/golden_v1.csv (spec Part 2, AC 1-4).

Read-only: this file is AML-SME-authored and deny-listed for the coding
agent (CLAUDE.md §4). These tests check it, never write to it.

AC 4's "boundary value" clause and AC 6 (ruleset re-derivation) are out
of scope here -- see coverage_report's docstring and WBS 4's plan.
"""

from pathlib import Path

from evaluation.harness.validate_golden import (
    check_header_exact,
    check_row_count,
    check_unique_alert_ids,
    coverage_report,
    load_golden_rows,
)

GOLDEN_V1_PATH = (
    Path(__file__).resolve().parents[2] / "evaluation" / "golden" / "v1" / "golden_v1.csv"
)


def test_header_matches_spec_part_4_2_exactly() -> None:
    check_header_exact(GOLDEN_V1_PATH)


def test_exactly_20_rows_with_unique_alert_ids() -> None:
    rows = load_golden_rows(GOLDEN_V1_PATH)
    check_row_count(rows, expected=20)
    check_unique_alert_ids(rows)


def test_every_row_parses_as_a_valid_golden_row() -> None:
    rows = load_golden_rows(GOLDEN_V1_PATH)
    assert len(rows) == 20


def test_every_routing_rule_has_at_least_2_alerts() -> None:
    rows = load_golden_rows(GOLDEN_V1_PATH)
    report = coverage_report(rows)
    for rule_number in range(1, 7):
        assert report[f"rule_{rule_number}"] >= 2, f"rule_{rule_number} has too few alerts"


def test_every_fail_safe_path_has_at_least_1_alert() -> None:
    rows = load_golden_rows(GOLDEN_V1_PATH)
    report = coverage_report(rows)
    for fail_safe_path in (
        "blocked_source",
        "empty_step",
        "screening_failed",
        "unknown_alert_type",
    ):
        assert report[fail_safe_path] >= 1, f"{fail_safe_path} has no covering alert"
