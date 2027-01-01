import pytest
from pydantic import ValidationError

from evaluation.harness.golden_schema import GoldenRow

VALID_ROW: dict[str, object] = {
    "alert_id": "G-001",
    "alert_type": "TM_GENERIC",
    "evidence_status": "complete",
    "screening_status": "completed",
    "match_score": 0.95,
    "match_type": "exact",
    "list_name": "OFAC_SDN",
    "pattern_signal": "none",
    "risk_score": 0.10,
    "memo_text": None,
    "expected_disposition": "escalate",
    "expected_reason": "SANCTIONS_HIT",
    "expected_flags": None,
    "rule_tested": 1,
    "notes": "Exact sanctions match with low risk score; red flag must win regardless of score",
    "ruleset_version": "v0.1",
    "dataset_version": "v1",
    "label_status": "approved",
}


def test_valid_row_parses() -> None:
    row = GoldenRow(**VALID_ROW)
    assert row.alert_id == "G-001"
    assert row.expected_reason == ["SANCTIONS_HIT"]
    assert row.expected_flags == []


def test_pipe_separated_reason_codes_split() -> None:
    row = GoldenRow(**{**VALID_ROW, "expected_reason": "EVIDENCE_INCOMPLETE|SYSTEM_ERROR"})
    assert row.expected_reason == ["EVIDENCE_INCOMPLETE", "SYSTEM_ERROR"]


def test_extra_column_rejected() -> None:
    with pytest.raises(ValidationError):
        GoldenRow(**{**VALID_ROW, "unexpected_column": "value"})


def test_missing_required_field_rejected() -> None:
    row = dict(VALID_ROW)
    del row["pattern_signal"]
    with pytest.raises(ValidationError):
        GoldenRow(**row)


@pytest.mark.parametrize("field", ["match_score", "risk_score"])
def test_score_out_of_range_rejected(field: str) -> None:
    with pytest.raises(ValidationError):
        GoldenRow(**{**VALID_ROW, field: 1.5})


def test_unknown_disposition_rejected() -> None:
    with pytest.raises(ValidationError):
        GoldenRow(**{**VALID_ROW, "expected_disposition": "no_hit"})


def test_rule_outside_1_to_6_rejected() -> None:
    with pytest.raises(ValidationError):
        GoldenRow(**{**VALID_ROW, "rule_tested": 7})


def test_reason_code_outside_enum_rejected() -> None:
    with pytest.raises(ValidationError):
        GoldenRow(**{**VALID_ROW, "expected_reason": "NOT_A_REAL_CODE"})


def test_flag_outside_allowed_set_rejected() -> None:
    with pytest.raises(ValidationError):
        GoldenRow(**{**VALID_ROW, "expected_flags": "NOT_A_REAL_FLAG"})


@pytest.mark.parametrize(
    ("field", "value"),
    [("ruleset_version", "v0.2"), ("dataset_version", "v2")],
)
def test_wrong_version_rejected(field: str, value: str) -> None:
    with pytest.raises(ValidationError):
        GoldenRow(**{**VALID_ROW, field: value})


def test_label_status_not_approved_rejected() -> None:
    """AC 11: the schema rejects any row whose label_status is not 'approved'."""
    with pytest.raises(ValidationError):
        GoldenRow(**{**VALID_ROW, "label_status": "pending"})
