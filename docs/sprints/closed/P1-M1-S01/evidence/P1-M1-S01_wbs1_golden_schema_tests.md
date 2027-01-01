# P1-M1-S01 — WBS 1 Test Evidence (Pydantic Schema & Validator Models)

**Scope:** `evaluation/harness/golden_schema.py`, `tests/unit/test_golden_schema.py`
**Spec:** §4.2 (column schema); §2 (AC 7, AC 11)
**Date:** 2026-12-22

## What this covers

- AC 7: "The validator and loader use Pydantic v2 models with `strict=True` and `extra=\"forbid\"` (ADR-001 §2); unit tests pass for the valid file and each invalid case in Part 4.6." — this evidence covers the model-level half (unit tests below); fixture-driven invalid-case tests against `evaluation/fixtures/synthetic/` are WBS 3's scope.
- AC 11: "The validator rejects any row whose `label_status` is not `approved`." — enforced directly via `Literal["approved"]` on `GoldenRow.label_status`.

## Test run

```
$ uv run pytest tests/unit/test_golden_schema.py -q
.............
13 passed in 0.01s
```

| Test | Checks |
| :--- | :--- |
| `test_valid_row_parses` | A real row (G-001) parses under `strict=True, extra="forbid"` |
| `test_pipe_separated_reason_codes_split` | `expected_reason`/`expected_flags` `\|`-separation (§4.1) |
| `test_extra_column_rejected` | `extra="forbid"` |
| `test_missing_required_field_rejected` | Required-field enforcement |
| `test_score_out_of_range_rejected` (`match_score`, `risk_score`) | 0–1 range |
| `test_unknown_disposition_rejected` | `expected_disposition` enum |
| `test_rule_outside_1_to_6_rejected` | `rule_tested` enum |
| `test_reason_code_outside_enum_rejected` | 05_HLD §1d reason-code enum |
| `test_flag_outside_allowed_set_rejected` | Flag enum |
| `test_wrong_version_rejected` (`ruleset_version`, `dataset_version`) | Fixed-version literals |
| `test_label_status_not_approved_rejected` | **AC 11** |

## Lint / format

```
$ uvx ruff check evaluation/harness/golden_schema.py tests/unit/test_golden_schema.py
All checks passed!
$ uvx ruff format --check evaluation/harness/golden_schema.py tests/unit/test_golden_schema.py
2 files already formatted
```

## Type checking

CLAUDE.md §8: no type checker is wired up in this repo yet. Not run; not fabricated.

## Supporting change

`pyproject.toml`: added `[tool.pytest.ini_options] pythonpath = ["."]` so tests can import the top-level `evaluation` package (it is not part of the `typology_core` editable install under `src/`). No guardrail, layer-rule or deny/ask-list path touched.

**Commit:** `P1-M1-S01 S1 T1` (this sprint's first Session 1 task commit — see git log for the hash).
