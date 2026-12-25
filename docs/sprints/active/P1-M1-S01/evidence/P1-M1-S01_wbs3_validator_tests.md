# P1-M1-S01 — WBS 3 Test Evidence (Invalid-case Fixtures & Unit Tests)

**Scope:** `evaluation/fixtures/synthetic/invalid_*.csv`, `tests/unit/test_validator.py`
**Spec:** §4.6, §2 (AC 7)
**Date:** 2026-12-25

## What this covers

AC 7: "unit tests pass for the valid file and each invalid case in Part 4.6." Part 4.6 lists 12 invalid cases. 8 were already covered — 7 at the Pydantic-model level (WBS 1, `test_golden_schema.py`) and 1 at the loader-output level (WBS 2, `test_loader.py`). This WBS re-exercises 7 of those through real fixture files end-to-end (CSV parse → coercion → `GoldenRow` validation, not just the model in isolation), and adds fixtures for the 2 cases that only make sense at file level.

**Duplicate `alert_id` (the 12th case) is intentionally not covered here** — no uniqueness check exists anywhere in the code yet, and AC 2 (uniqueness) is WBS 4's scope, not WBS 3's. Deferred by explicit decision, not an oversight.

## Fixtures and what each proves

| Fixture | §4.6 case | Mechanism |
| :--- | :--- | :--- |
| `invalid_score_out_of_range.csv` | score outside 0–1 | `risk_score=1.50` exceeds `le=1` |
| `invalid_unknown_disposition.csv` | unknown disposition | `expected_disposition="no_hit"` not in the `Literal` |
| `invalid_rule_outside_range.csv` | rule outside 1–6 | `rule_tested=7` not in `Literal[1..6]` |
| `invalid_reason_code_outside_enum.csv` | reason code outside enum | `expected_reason="NOT_A_REAL_CODE"` |
| `invalid_flag_outside_allowed_set.csv` | flag outside allowed set | `expected_flags="NOT_A_REAL_FLAG"` |
| `invalid_wrong_ruleset_version.csv` | wrong `ruleset_version` | `ruleset_version="v0.2"` |
| `invalid_label_status_not_approved.csv` | `label_status` not approved | `label_status="pending"` |
| `invalid_missing_column.csv` | missing column | `evidence_status` header+value dropped entirely; required field absent |
| `invalid_extra_column.csv` | extra column | `unexpected_field` header added; `extra="forbid"` rejects it |
| `invalid_columns_out_of_order.csv` | columns out of order | `alert_type`/`evidence_status` header **names** swapped, data left in original position — `csv.DictReader` binds by name, so the value meant for `alert_type` lands under `evidence_status` and fails its `Literal` check |

Not re-fixtured (already proven elsewhere): "a label column appearing in the loader's output" — WBS 2's `test_pipeline_inputs_never_contain_a_label_column` already covers this at the loader-output level with an inline CSV; a dedicated fixture file would be redundant.

## Test run

```
$ uv run pytest tests/unit/test_validator.py -v
tests/unit/test_validator.py::test_invalid_fixture_rejected[invalid_score_out_of_range.csv] PASSED
tests/unit/test_validator.py::test_invalid_fixture_rejected[invalid_unknown_disposition.csv] PASSED
tests/unit/test_validator.py::test_invalid_fixture_rejected[invalid_rule_outside_range.csv] PASSED
tests/unit/test_validator.py::test_invalid_fixture_rejected[invalid_reason_code_outside_enum.csv] PASSED
tests/unit/test_validator.py::test_invalid_fixture_rejected[invalid_flag_outside_allowed_set.csv] PASSED
tests/unit/test_validator.py::test_invalid_fixture_rejected[invalid_wrong_ruleset_version.csv] PASSED
tests/unit/test_validator.py::test_invalid_fixture_rejected[invalid_label_status_not_approved.csv] PASSED
tests/unit/test_validator.py::test_invalid_fixture_rejected[invalid_missing_column.csv] PASSED
tests/unit/test_validator.py::test_invalid_fixture_rejected[invalid_extra_column.csv] PASSED
tests/unit/test_validator.py::test_invalid_fixture_rejected[invalid_columns_out_of_order.csv] PASSED
10 passed in 0.02s
```

Full suite: `uv run pytest -q` → 27 passed (17 before WBS 3, +10 net-new).

## Lint / format

```
$ uv run ruff check .
All checks passed!
$ uv run ruff format --check .
84 files already formatted
```

## Type checking

CLAUDE.md §8: no type checker is wired up in this repo yet. Not run; not fabricated.

## Review

Review Tier `[SELF-APPROVE + TEST-READ]` — reviewer should read these tests; no separate CONCUR gate required before ACT.

**Commit:** `P1-M1-S01 S1 T3` (`e1eec7d`) — see git log for the hash.
