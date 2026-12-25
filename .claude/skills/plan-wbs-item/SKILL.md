---
name: plan-wbs-item
description: Produce the PLAN for one WBS item from the Active Sprint Session Execution Registry in .claude/memory.md, and establish whether CONCUR is needed before ACT (Stage 3, AI SDLC).
---

Given a WBS item reference (e.g. "WBS 2"):

1. Read `.claude/memory.md`'s "Active Sprint Session Execution Registry" table and locate the row for that WBS item. Note the Sprint ID from the table's header (e.g. `P1-M1-S01`).
   - If the row's Status is already `Done`, stop and say so.
   - If the WBS item isn't in the table, stop and ask for the correct ID.
2. From the row, read: Split, Session, Scope/Files (paths, spec §-anchors, test IDs, gate flags), Review Tier, Builder Reasoning.
3. Read the cited §-anchors and acceptance criteria in `docs/sprints/active/<SprintID>/<SprintID>_spec.md` and, for audit-relevant criteria, `<SprintID>_spec_audit.md`. Ground the plan only in what these state — never invent requirements they don't contain.
4. Check the Scope/Files list against `CLAUDE.md` §4 (Paths you must not change) and §2/§3 (guardrails and layer rules). If any file falls under the deny list, or under the "ask before touching" list, flag this immediately instead of planning around it.
5. Draft the PLAN (per `docs/06_AI_SDLC_Development_Build_Phase.md` Stage 3): files to create/modify, design approach, dependencies, the tests the row's gate flags require (e.g. "RED tests only", "Red-once proof", "Wrapper-routed", "Live DB", "Revert sandbox edits"), and an ordered implementation sequence. Match depth to Builder Reasoning — Low means a short, direct plan; Medium means more explicit trade-off discussion.
6. Apply the stop-and-re-classify rule (`CLAUDE.md` §5): if schema, API-contract, PII, security or permission impact appears that the row's Review Tier doesn't already cover, stop and say the session needs re-classification (and that this must be logged in the sprint change log) before anything proceeds.
7. State the CONCUR requirement from the row's Review Tier:
   - `[SELF-APPROVE]` or `[SELF-APPROVE + TEST-READ]`: present the plan; it may proceed straight to the `act-wbs-item` skill. For TEST-READ, note the reviewer should still read the tests.
   - `[ARCHITECT REVIEW]`: present the plan and explicitly ask the architect/reviewer for CONCUR in this conversation. Do not run `act-wbs-item` for this item until concurrence is given.
8. Do not create, edit, or delete any implementation files in this skill — PLAN only.
