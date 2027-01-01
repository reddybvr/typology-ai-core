"""Tests for run_validator / write_validator_evidence (spec Part 3)."""

import hashlib
from pathlib import Path

from evaluation.harness.validate_golden import run_validator, write_validator_evidence

GOLDEN_V1_PATH = (
    Path(__file__).resolve().parents[2] / "evaluation" / "golden" / "v1" / "golden_v1.csv"
)
INVALID_FIXTURE_PATH = (
    Path(__file__).resolve().parents[2]
    / "evaluation"
    / "fixtures"
    / "synthetic"
    / "invalid_unknown_disposition.csv"
)


def test_run_validator_passes_on_the_real_golden_file() -> None:
    result = run_validator(GOLDEN_V1_PATH)
    assert result["pass"] is True
    assert result["dataset_version"] == "v1"
    assert result["ruleset_version"] == "v0.1"
    assert result["row_count"] == 20
    assert result["sha256"] == hashlib.sha256(GOLDEN_V1_PATH.read_bytes()).hexdigest()
    assert result["coverage"] == {
        "rule_1": 4,
        "rule_2": 4,
        "rule_3": 3,
        "rule_4": 2,
        "rule_5": 3,
        "rule_6": 4,
        "blocked_source": 1,
        "empty_step": 1,
        "screening_failed": 1,
        "unknown_alert_type": 1,
    }


def test_run_validator_fails_without_raising_on_a_bad_file() -> None:
    result = run_validator(INVALID_FIXTURE_PATH)
    assert result["pass"] is False
    assert result["row_count"] == 0


def test_write_validator_evidence_writes_key_fields(tmp_path: Path) -> None:
    result = run_validator(GOLDEN_V1_PATH)
    output_path = write_validator_evidence(result, tmp_path / "evidence.md")
    text = output_path.read_text(encoding="utf-8")
    assert "PASS" in text
    assert str(result["sha256"]) in text
    assert "dataset_version:** v1" in text
    assert "rule_1" in text
