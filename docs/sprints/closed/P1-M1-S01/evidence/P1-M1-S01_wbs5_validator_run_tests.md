# P1-M1-S01 — WBS 5 Test Evidence (Validator Evidence Output)

**Scope:** `evaluation/harness/validate_golden.py` (additions), `tests/unit/test_validator_run.py`
**Spec:** §3 (Observability)
**Date:** 2026-12-26

## What this covers

Spec Part 3: "Each validator run writes to `docs/sprints/active/P1-M1-S01/evidence/`: run timestamp, `dataset_version`, `ruleset_version`, SHA-256 of `golden_v1.csv`, row count, coverage counts and pass/fail." `run_validator` produces that result (catching failures instead of raising); `write_validator_evidence` writes it to a markdown file.

This is **code test evidence**, distinct from `P1-M1-S01_validator_run.md` (the actual spec Part 3 deliverable — a real validator run's output, committed separately).

## Test run

```
$ uv run pytest tests/unit/test_validator_run.py -v
tests/unit/test_validator_run.py::test_run_validator_passes_on_the_real_golden_file PASSED
tests/unit/test_validator_run.py::test_run_validator_fails_without_raising_on_a_bad_file PASSED
tests/unit/test_validator_run.py::test_write_validator_evidence_writes_key_fields PASSED
3 passed in 0.02s
```

| Test | Checks |
| :--- | :--- |
| `test_run_validator_passes_on_the_real_golden_file` | Against the real file: `pass is True`, correct `dataset_version`/`ruleset_version`/`row_count`, SHA-256 matches an independently computed hash, coverage dict matches the known values |
| `test_run_validator_fails_without_raising_on_a_bad_file` | Against a WBS 3 invalid fixture: `pass is False`, no exception raised |
| `test_write_validator_evidence_writes_key_fields` | The written markdown file contains the PASS/FAIL marker, the SHA-256, `dataset_version`, and a coverage key |

Full suite: `uv run pytest -q` → 35 passed (32 before WBS 5, +3 net-new).

## Lint / format

```
$ uv run ruff check evaluation/harness/validate_golden.py tests/unit/test_validator_run.py
All checks passed!
$ uv run ruff format --check evaluation/harness/validate_golden.py tests/unit/test_validator_run.py
2 files already formatted
```

## Type checking

CLAUDE.md §8: no type checker is wired up in this repo yet. Not run; not fabricated.

## Review

Review Tier `[SELF-APPROVE]` — no CONCUR gate required before ACT.

**Commit:** `P1-M1-S01 S1 T5` (`11aa4a5`) — see git log for the hash.
