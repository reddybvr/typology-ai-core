from pathlib import Path

from evaluation.harness.golden_schema import INPUT_COLUMNS, GoldenRow
from evaluation.harness.validate_golden import load_golden_rows, load_pipeline_inputs

_HEADER = (
    "alert_id,alert_type,evidence_status,screening_status,match_score,match_type,"
    "list_name,pattern_signal,risk_score,memo_text,expected_disposition,"
    "expected_reason,expected_flags,rule_tested,notes,ruleset_version,"
    "dataset_version,label_status"
)
_VALID_ROW = (
    "G-001,TM_GENERIC,complete,completed,0.95,exact,OFAC_SDN,none,0.10,,"
    "escalate,SANCTIONS_HIT,,1,Exact sanctions match with low risk score"
    " red flag must win regardless of score,v0.1,v1,approved"
)

_LABEL_COLUMNS = {
    "expected_disposition",
    "expected_reason",
    "expected_flags",
    "rule_tested",
    "notes",
    "ruleset_version",
    "dataset_version",
    "label_status",
}


def _write_csv(path: Path, *rows: str) -> Path:
    csv_path = path / "golden.csv"
    csv_path.write_text("\n".join((_HEADER, *rows)) + "\n", encoding="utf-8")
    return csv_path


def test_pipeline_inputs_contain_only_allowlisted_columns(tmp_path: Path) -> None:
    csv_path = _write_csv(tmp_path, _VALID_ROW)
    result = load_pipeline_inputs(csv_path)
    assert set(result[0]) == set(INPUT_COLUMNS)


def test_pipeline_inputs_never_contain_a_label_column(tmp_path: Path) -> None:
    csv_path = _write_csv(tmp_path, _VALID_ROW)
    result = load_pipeline_inputs(csv_path)
    for label_column in _LABEL_COLUMNS:
        assert label_column not in result[0]


def test_pipeline_inputs_preserve_input_values(tmp_path: Path) -> None:
    csv_path = _write_csv(tmp_path, _VALID_ROW)
    result = load_pipeline_inputs(csv_path)
    assert result[0]["alert_type"] == "TM_GENERIC"
    assert result[0]["risk_score"] == 0.10
    assert result[0]["match_score"] == 0.95
    assert result[0]["memo_text"] is None


def test_load_golden_rows_returns_full_rows_including_labels(tmp_path: Path) -> None:
    csv_path = _write_csv(tmp_path, _VALID_ROW)
    rows = load_golden_rows(csv_path)
    assert isinstance(rows[0], GoldenRow)
    assert rows[0].expected_disposition == "escalate"
