---
name: act-wbs-item
description: Implement the approved PLAN for one WBS item from the Active Sprint Session Execution Registry in .claude/memory.md — ACT, VERIFY, COMMIT, EVIDENCE (Stage 3, AI SDLC). Run after plan-wbs-item and, where required, CONCUR.
---

Given a WBS item reference (e.g. "WBS 2"):

1. Read `.claude/memory.md`'s "Active Sprint Session Execution Registry" table and locate the row for that WBS item. Note the Sprint ID from the table's header (e.g. `P1-M1-S01`), and the row's Split, Session, Scope/Files, Review Tier.
   - If Status is already `Done`, stop and say so.
   - If the WBS item isn't in the table, stop and ask for the correct ID.
2. Confirm CONCUR before touching any file:
   - `[ARCHITECT REVIEW]`: confirm explicit concurrence was given in this conversation (from a prior `plan-wbs-item` run or directly from the reviewer). If it wasn't, stop and ask for it — do not proceed to ACT.
   - `[SELF-APPROVE]` / `[SELF-APPROVE + TEST-READ]`: proceeding without a separate ask is fine, but a PLAN should already exist for this item.
3. **ACT** — implement only the files listed in the row's Scope/Files. Follow `CLAUDE.md` exactly:
   - §2 guardrails (no model judgment in dispositions, red flags force escalation, failures route to Medium never False Positive, no raw PII outside the Secure Enclave, read-only on source systems, no ground-truth leakage, LLM never supplies facts).
   - §3 layer rules (no LLM vendor SDK outside `adapters/llm/`; routing/`red_flags.py`/`failsafe.py` never call the model port; nothing in `src/` imports `services/` or `scripts/`; HLD code samples are pseudo-code — implement in Python).
   - §4 — never edit a deny-list path; stop and ask before editing an ask-list path.
   - If schema, API-contract, PII, security or permission impact appears that the row's Review Tier didn't anticipate, stop immediately (stop-and-re-classify rule, §5) and say the session needs re-classification, logged in the sprint change log, before ACT continues.
4. **VERIFY** — run `uv run ruff check .`, `uv run ruff format --check .`, and `uv run pytest`, plus any gate flag named in Scope/Files (e.g. RED tests only, Red-once proof, Wrapper-routed, Live DB, Revert sandbox edits). Record the test delta. `CLAUDE.md` §8 states no type checker is wired up yet — don't run or fabricate a mypy result even though the registry template mentions one.
5. **COMMIT** — only after VERIFY passes, one commit for this WBS task. Message format: `<SprintID> S<session> T<task>: <summary>` (e.g. `P1-M1-S01 S1 T2: add Secure Enclave screening port`), using the Sprint ID, Session and WBS/task numbers from the row. Don't batch other WBS items into this commit.
6. **EVIDENCE** — note the commit ID, a git diff summary, and the test results. If this sprint requires an evidence artifact, add it under `docs/sprints/active/<SprintID>/evidence/`.
7. Update `.claude/memory.md`: set this row's Status to `Done`, append its Audit Notes line (test delta, lint/format status, commit/evidence ref), and, if this was WBS 1, fill in the Gate 4 Base Hash and Baseline fields.
