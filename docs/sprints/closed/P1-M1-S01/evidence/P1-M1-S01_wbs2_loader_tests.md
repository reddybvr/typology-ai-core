# P1-M1-S01 — WBS 2 Test Evidence (Loader & Leakage Prevention)

**Scope:** `evaluation/harness/validate_golden.py`, `tests/unit/test_loader.py`
**Spec:** §2 (AC 5)
**Date:** 2026-12-25

## What this covers

- AC 5 / guardrail #6: "No ground-truth leakage: the loader returns only the input columns in Part 4.2 (allowlist); a unit test fails if any label column reaches the loader's output; no input value hints at the expected answer." Spec audit dimension 06 cites the same requirement.
- `load_pipeline_inputs()` projects each validated `GoldenRow` to only `INPUT_COLUMNS` (WBS 1's allowlist) via `model_dump(include=...)`. `load_golden_rows()` is the full parse (labels included), used only internally / by the evaluator, never passed to a pipeline stage.

## Test run

```
$ uv run pytest tests/unit/test_loader.py -v
tests/unit/test_loader.py::test_pipeline_inputs_contain_only_allowlisted_columns PASSED
tests/unit/test_loader.py::test_pipeline_inputs_never_contain_a_label_column PASSED
tests/unit/test_loader.py::test_pipeline_inputs_preserve_input_values PASSED
tests/unit/test_loader.py::test_load_golden_rows_returns_full_rows_including_labels PASSED
4 passed in 0.02s
```

| Test | Checks |
| :--- | :--- |
| `test_pipeline_inputs_contain_only_allowlisted_columns` | **AC 5 allowlist clause** — output keys exactly equal `INPUT_COLUMNS` |
| `test_pipeline_inputs_never_contain_a_label_column` | **AC 5 literal clause** — every label column explicitly checked absent from the output |
| `test_pipeline_inputs_preserve_input_values` | Input values round-trip correctly (not spec-required; added for confidence that the loader does more than strip columns — see CONCUR note in `.claude/memory.md` WBS 2 Audit Notes) |
| `test_load_golden_rows_returns_full_rows_including_labels` | Confirms `load_golden_rows` (full parse) and `load_pipeline_inputs` (allowlisted) genuinely differ |

Full suite: `uv run pytest -q` → 17 passed (13 before WBS 2, +4 net-new).

## Lint / format

```
$ uv run ruff check evaluation/harness/validate_golden.py tests/unit/test_loader.py
All checks passed!
$ uv run ruff format --check evaluation/harness/validate_golden.py tests/unit/test_loader.py
2 files already formatted
```

Note: at the time WBS 2 was committed (`6b36880`), `ruff` was not yet a declared dependency and `uv run ruff` failed outright; that was corrected separately (`P1-M1-S01 S0 T0`, commit `167e8f3`), not as part of WBS 2's own scope. The output above reflects the corrected, working state.

## Type checking

CLAUDE.md §8: no type checker is wired up in this repo yet. Not run; not fabricated.

## CONCUR

Logged in `.claude/memory.md`, WBS 2 Audit Notes: approved by reddybvr (Engineering Lead), 2026-12-25.

**Commit:** `P1-M1-S01 S1 T2` (`6b36880`) — see git log for the hash.
