"""Pydantic v2 schema for evaluation/golden/v1/golden_v1.csv rows (spec Part 4.2)
and the input-column allowlist (spec §4.7).
"""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

ReasonCode = Literal[
    "SANCTIONS_HIT",
    "SANCTIONS_PARTIAL_MATCH",
    "PEP_HIT",
    "ADVERSE_MEDIA",
    "STRUCTURING",
    "FAN_OUT",
    "FAN_IN",
    "CYCLE",
    "SCORE_HIGH",
    "SCORE_GRAY_ZONE",
    "LOW_RISK_NO_FLAGS",
    "EVIDENCE_INCOMPLETE",
    "SYSTEM_ERROR",
    "NO_PLAYBOOK",
]

Flag = Literal["SYSTEM_ERROR", "NO_PLAYBOOK", "POSSIBLE_INJECTION"]

# Input columns only (guardrail #6 — no ground-truth leakage): the loader
# (validate_golden.py) uses this to keep label columns out of its output.
INPUT_COLUMNS: frozenset[str] = frozenset(
    {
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
    }
)


def _split_pipe_separated(value: object) -> object:
    if value is None:
        return []
    if isinstance(value, str):
        return [item.strip() for item in value.split("|") if item.strip()]
    return value


class GoldenRow(BaseModel):
    """One row of golden_v1.csv.

    Blank-cell and numeric-string coercion from raw CSV text is the loader's
    job; under strict=True this model expects already-typed values (e.g. a
    real float for match_score, not the string "0.95").
    """

    model_config = ConfigDict(strict=True, extra="forbid")

    # Key
    alert_id: str = Field(pattern=r"^G-\d{3}$")

    # Input columns
    alert_type: str = Field(min_length=1)
    evidence_status: Literal["complete", "blocked_source", "empty_step"]
    screening_status: Literal["completed", "failed"]
    match_score: float | None = Field(default=None, ge=0, le=1)
    match_type: Literal["exact", "fuzzy", "alias", "transliteration"] | None = None
    list_name: Literal["OFAC_SDN", "UN", "EU", "UK_HMT", "PEP", "ADVERSE_MEDIA"] | None = None
    pattern_signal: Literal["none", "fan_out", "fan_in", "cycle", "structuring"]
    risk_score: float | None = Field(default=None, ge=0, le=1)
    memo_text: str | None = None

    # Label columns
    expected_disposition: Literal["fp", "medium", "escalate"]
    expected_reason: list[ReasonCode] = Field(min_length=1)
    expected_flags: list[Flag] = Field(default_factory=list)
    rule_tested: Literal[1, 2, 3, 4, 5, 6]
    notes: str = Field(min_length=1)
    ruleset_version: Literal["v0.1"]
    dataset_version: Literal["v1"]
    label_status: Literal["approved"]

    @field_validator("expected_reason", "expected_flags", mode="before")
    @classmethod
    def _split_pipe(cls, value: object) -> object:
        return _split_pipe_separated(value)
