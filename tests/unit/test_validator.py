"""Invalid-case fixture tests (spec Part 4.6, AC 7).

Each fixture under evaluation/fixtures/synthetic/ exercises the full
load_golden_rows pipeline (CSV parsing -> coercion -> GoldenRow
validation), not just the Pydantic model in isolation (see
test_golden_schema.py for the model-level equivalents).

Duplicate alert_id (the 12th case in Part 4.6) is intentionally not
covered here: no uniqueness check exists yet, and AC 2 (alert_id
uniqueness) is WBS 4's scope, not WBS 3's.
"""

from pathlib import Path

import pytest
from pydantic import ValidationError

from evaluation.harness.validate_golden import load_golden_rows

FIXTURES_DIR = Path(__file__).resolve().parents[2] / "evaluation" / "fixtures" / "synthetic"


@pytest.mark.parametrize(
    "fixture_name",
    [
        "invalid_score_out_of_range.csv",
        "invalid_unknown_disposition.csv",
        "invalid_rule_outside_range.csv",
        "invalid_reason_code_outside_enum.csv",
        "invalid_flag_outside_allowed_set.csv",
        "invalid_wrong_ruleset_version.csv",
        "invalid_label_status_not_approved.csv",
        "invalid_missing_column.csv",
        "invalid_extra_column.csv",
        "invalid_columns_out_of_order.csv",
    ],
)
def test_invalid_fixture_rejected(fixture_name: str) -> None:
    with pytest.raises(ValidationError):
        load_golden_rows(FIXTURES_DIR / fixture_name)
