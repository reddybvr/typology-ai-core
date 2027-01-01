# Scrum Planner

> **Parent Index:** [`00_Project-Readme.md`](../00_Project-Readme.md)  
> **Governing Processes:** [`06_AI_SDLC_Development_Build_Phase.md`](../06_AI_SDLC_Development_Build_Phase.md) | [`07_stage_gates_and_remediation.md`](../07_stage_gates_and_remediation.md)

## 1. Sprint-Cycle Templates

Standardized templates used for planning, closing, and carrying lessons across sprints.

| File | Audience | Use It For | Owner |
| :--- | :--- | :--- | :--- |
| [`10_comprehension_grid.md`](10_comprehension_grid.md) | Engineering team, AML SME | Filled at sprint start for readiness checks, understanding checks, and sign-off (**Gate G0**, AI SDLC §16). | PM / Engineering Lead |
| [`08_definition_of_done.md`](08_definition_of_done.md) | Engineering team, reviewers | Verifying sprint completion against the nine-step Definition of Done. | PM / Engineering Lead |
| [`14_sprint_retrospective_template.md`](14_sprint_retrospective_template.md) | Retrospective participants (AI SDLC §11) | Conducting the retrospective: the six §11 evidence-based questions, Lessons Learned Register inputs, and sprint close checks (**Gate G7**). | PM / Engineering Lead |
| [`15_lessons_learned_register.md`](15_lessons_learned_register.md) | Engineering team, PM | Tracking cross-sprint lessons from retrospectives and audit findings; reviewed at sprint start. | PM / Engineering Lead |

---

## 2. Initialize Session Execution Registry (Cline — `PLAN MODE`)

1. **Generate Registry:** Open a new Cline chat in **PLAN MODE** (`PLANNER_MODEL`) and run `/plan-wbs-registry`.
2. **Verify & Persist:** Review the generated execution table, then toggle to **ACT MODE** to write the output to `.claude/memory.md`.

### Single-Table Registry Schema (`.claude/memory.md` Reference)

Use the exact schema below when initializing or validating `.claude/memory.md`:

````markdown
# Active Sprint Session Execution Registry (Sprint <SPRINT_ID> — <SPEC_ID>)

**Current Task Focus:** <SPLIT>, Session 1 — WBS 1: <Title>
**Gate 4 Base Hash:** `<to be recorded in WBS 1>`
**Baseline after WBS 1:** `pytest -q` `<N>` passed | `mypy --strict src/` `<N>` files | `git ls-tree` `<N>`
**Suite Tally (Net-New Arithmetic):** `<BASE>` baseline + `<DELTA>` net-new = `<TARGET>`
**Escaped Review Defects per WBS (defects passing Cline GREEN and caught later — `[found | escaped]`):** `<[0 | 0]>`

<!--
SCHEMA & PARSING RULES:
- Row Order: Strictly by execution sequence (Split -> Session).
- Scope / Files: Full repo-relative paths, Spec § anchors + Test IDs, and applicable gate flags:
  (RED tests only) | (Red-once proof) | (Wrapper-routed) | (Live DB) | (Revert sandbox edits)
- Review Tier: [SELF-APPROVE] | [SELF-APPROVE + TEST-READ] | [ARCHITECT REVIEW]
- Builder Reasoning: Medium (for [ARCHITECT REVIEW]) | Low (for [SELF-APPROVE*])
- Status: Pending | Done
-->

| Split | Session | WBS Item & Target | Scope / Files (Full Paths, Spec Anchors & Test IDs, Special Gates) | Net-New | Review Tier | Builder Reasoning | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `<Split A>` | Session 1 | WBS 1: `<Target>` | `<Full repo-relative paths>`; Spec: §`<sec>` (`<Test IDs>`); Gates: `(Wrapper-routed)` | +0 | `[ARCHITECT REVIEW]` | Medium | Pending |

# Audit Notes
- **WBS 1:** <!-- append-only, 1 line: test delta, mypy status, commit/evidence ref -->

# Lessons Learnt Summary
- **L1 (WBS 1):** <!-- Reusable engineering/process rule distilled from sprint execution -->

