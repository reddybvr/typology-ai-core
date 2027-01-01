# P1-M1-S01 — WBS 4 Test Evidence (Golden Data v1 Verification)

**Scope:** `evaluation/harness/validate_golden.py` (additions), `tests/unit/test_golden_v1_file.py`
**Spec:** §4.4, §4.5, §2 (AC 1-4)
**Date:** 2026-12-25

## Reframe note

WBS 4 was originally scoped as "Draft Golden Data v1" against `evaluation/golden/v1/golden_v1.csv` directly. That path is deny-listed (CLAUDE.md §4 — "never edited by an agent") and the file already exists: authored by the AML SME and committed via PR #3/#4 (see `P1-M1-S01_golden_v1_pr.md`), satisfying AC 9 already. Reframed, with CONCUR (`.claude/memory.md`, WBS 4 Audit Notes, approved by reddybvr 2026-12-25), to verification code against the existing file — read-only, never written.

## What this covers

- **AC 1:** "exists with exactly the columns in Part 4.2, in that order." → `check_header_exact`.
- **AC 2:** "exactly 20 data rows and `alert_id` is unique." → `check_row_count`, `check_unique_alert_ids` (the uniqueness half intentionally skipped in WBS 3 — AC 2 is this WBS's cited scope).
- **AC 4 (partial):** "every routing rule 1–6 has at least 2 alerts; each fail-safe path... has at least 1 alert" → `coverage_report`.

**Not covered, by design:**
- AC 4's third clause ("each boundary value in Part 4.4 has 1 alert") — Part 4.4 doesn't enumerate a discrete checklist of boundary values; automating this would mean inventing one. Left as the manual/human-readable check spec Part 4.5 already provides ("Stage 1 self-check: all 20 labels re-derived... 0 mismatches").
- AC 6 (ruleset re-derivation, 20/20 match) — spec audit dimension 08 names this an explicit **G5 auditor** task (independent re-derivation), not a build-sprint deliverable.

## Test run

```
$ uv run pytest tests/unit/test_golden_v1_file.py -v
tests/unit/test_golden_v1_file.py::test_header_matches_spec_part_4_2_exactly PASSED
tests/unit/test_golden_v1_file.py::test_exactly_20_rows_with_unique_alert_ids PASSED
tests/unit/test_golden_v1_file.py::test_every_row_parses_as_a_valid_golden_row PASSED
tests/unit/test_golden_v1_file.py::test_every_routing_rule_has_at_least_2_alerts PASSED
tests/unit/test_golden_v1_file.py::test_every_fail_safe_path_has_at_least_1_alert PASSED
5 passed in 0.01s
```

Full suite: `uv run pytest -q` → 32 passed (27 before WBS 4, +5 net-new).

## Coverage report against the real file

```python
>>> coverage_report(load_golden_rows(Path("evaluation/golden/v1/golden_v1.csv")))
{'rule_1': 4, 'rule_2': 4, 'rule_3': 3, 'rule_4': 2, 'rule_5': 3, 'rule_6': 4,
 'blocked_source': 1, 'empty_step': 1, 'screening_failed': 1, 'unknown_alert_type': 1}
```

Matches spec Part 4.5's documented counts exactly ("Count per rule: 1 → 4, 2 → 4, 3 → 3, 4 → 2, 5 → 3, 6 → 4").

## Lint / format

```
$ uv run ruff check .
All checks passed!
$ uv run ruff format --check .
86 files already formatted
```

## Type checking

CLAUDE.md §8: no type checker is wired up in this repo yet. Not run; not fabricated.

## Review

Review Tier `[ARCHITECT REVIEW]` — CONCUR logged in `.claude/memory.md`, WBS 4 Audit Notes (approved by reddybvr, 2026-12-25), before ACT.

**Commit:** `P1-M1-S01 S1 T4` (`838a3e6`) — see git log for the hash.
