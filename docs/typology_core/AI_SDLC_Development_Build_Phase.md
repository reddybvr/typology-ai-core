# AI SDLC — Development / Build Phase

**Status:** Working draft for internal review
**Version:** 0.6
**Last updated:** 2026-11-11
**Owner:** PM / Engineering Lead
**Scope:** Build phase only. Excludes project initiation, business-case approval, production deployment and post-production monitoring.

---

**Principle:** Specification → Controlled Build → Evidence → Evaluation → Independent Challenge → Quality Gate → Retrospective → Handshake. AI tools are execution engines and can be replaced without changing this SDLC; the durable architecture is the specifications, controls, evidence, evaluations and gates.

**Sprint ID:** `P<phase>-S<sprint>`, e.g. `P1-S03` (Phase 1, Sprint 3). Sprint numbers restart at S01 in each phase. Every sprint file is named `<SprintID>_<artifact>.md`, e.g. `P1-S03_changelog.md`.

**Related files:**

| File | Used for |
|---|---|
| `sprint_comprehension_grid_template.md` | G0 sprint start |
| `sprint_spec_audit_template.md` | Audit specification (Stage 1) |
| `sprint_audit_report_template.md` | Audit report (Stage 5) |
| `sprint_retrospective_template.md` | Retrospective (Stage 7) |
| `sprint_changelog_template.md` | Change log: what must be logged and required columns |
| `lessons_learned_register.md` | Lessons kept across sprints |
| `definition_of_done.md` | When a sprint is done |
| `stage_gates_and_remediation.md` | Gates G0–G8, project mandatory controls, remediation rules |
| `build_phase_checklist.md` | Guardrails, data leakage and injection checklist (G4) |

---

# 1. Mental Model and Roles

| Stage | Done by | Role | Gate |
|---|---|---|---|
| 1. Development Specification | Claude.ai / strategic AI | Define WHAT is built and the acceptance/audit criteria | G0 (entry), G1 |
| 2. Session / WBS Planning | Claude Code / Google AI | Decompose the sprint into bounded sessions and tasks | G2 |
| 3. Agentic Development | Claude Code in the IDE | BUILD the approved scope: PLAN → CONCUR → ACT → VERIFY → COMMIT → EVIDENCE | G3 (per session) |
| 4. AI-Specific Evaluation | Evaluation harness | PROVE behaviour within thresholds | G4 |
| 5. Independent AI Audit | Gemini (or a model separate from the builder) + deterministic evidence | CHALLENGE the build against predefined criteria | G5 |
| 6. Development Quality Gate | Named human approver | DECIDE whether the sprint is complete | G6 |
| 7. Sprint Retrospective | Retrospective participants (Section 8) | VERIFY the current sprint through its retrospective; log lessons for the next sprint | G7 |
| 8. Handshake | Sprint team | CONFIRM all sprint work is done, or HAND OFF unfinished work to the next sprint | G8 |

Gates and remediation: `stage_gates_and_remediation.md`. On failure, work returns to the stage where the fault started.

# 2. Stage 1 — Development Specification

The strategic AI converts approved project, MVP and architecture documents into an implementation-ready sprint:
- Break the MVP into features and buildable sprint increments.
- Define functional and non-functional acceptance criteria before coding.
- Write the audit specification before the coding agent sees any implementation, so criteria cannot move after the solution exists.
- Write governance, regulatory and observability requirements as testable acceptance criteria in the audit specification, using the audit dimensions (Section 6). Where applicable, the build must emit trace/correlation IDs, model and prompt versions, latency, token/cost metadata, tool-call traces, guardrail events, failures/fallbacks and agent execution traces. Trace continuity (one trace ID across all steps), redaction and failure-path traces are verified by tests in Stage 4.
- Golden data is versioned, and the version is recorded on every evaluation run.

**Artifacts:** `<SprintID>_spec.md`, `<SprintID>_spec_audit.md`

**Evaluation harness co-design:** for AI/agentic features, golden datasets and trajectory tests are drafted or co-reviewed in this stage — never written by the coding agent after it builds the feature, which would align tests to the build instead of the requirement.

# 3. Stage 2 — Session / WBS Planning

The planning agent splits the sprint into bounded sessions and WBS tasks, identifies dependencies, and sets each session's concurrence level. The Session Register traces Sprint → Session → WBS Task → Commit → Evidence → Audit Finding.

| Session | WBS / Tasks | Purpose | Review Gate (concurrence level) | Status |
|---|---|---|---|---|
| S1 (example) | T1, T2 | AI / integration capability | Standard — AI/solution architect | Planned |

**Concurrence levels** (set at planning, not at CONCUR time):
- **Auto-approved:** no schema, API-contract or security-boundary impact (e.g. refactor inside an approved module); logged, not gated. If schema, API, PII, security or permission impact appears during the build, the session stops and is re-classified before ACT continues; logged in the change log.
- **Standard (default):** architect or designated reviewer approves before ACT.
- **Elevated:** Secure Enclave, red-flag routing, PII handling, or model/vendor selection; named-role sign-off (e.g. Security Engineer, AML SME).

# 4. Stage 3 — Agentic Development

| Step | Purpose |
|---|---|
| PLAN | Agent proposes files, design changes, dependencies, tests and steps |
| CONCUR | Where a review gate applies, reviewer approves or adjusts the plan at the level set in Stage 2 |
| ACT | Agent implements only the approved session scope |
| VERIFY | Unit, integration, static/security and applicable AI-specific tests |
| COMMIT | Commit only after VERIFY passes; one commit per session (or WBS task), with the Sprint ID, session and task IDs in the message |
| EVIDENCE | Commit IDs, git diff, test results, decisions, exceptions, evaluation evidence |

Material changes after approval are logged in `<SprintID>_changelog.md` (see `sprint_changelog_template.md`).

# 5. Stage 4 — AI-Specific Evaluation

A git diff cannot show whether an AI capability behaves correctly; an evaluation harness must. Fixtures trace back to the Stage 1 harness. The audit does not start until G4 passes.

| Dimension | Examples |
|---|---|
| Functional | Acceptance criteria, deterministic business rules, API and integration behaviour |
| Generation | Groundedness, relevance, hallucination rate, citation correctness |
| Agentic | Task completion, tool selection, parameter accuracy, trajectory, loop/fallback/escalation |
| Safety / Security | Prompt injection, jailbreak, data leakage, unauthorised tool/action |
| Compliance | Recommendation only, nothing auto-closed; red-flag alerts escalated; failures routed to Medium, never False Positive; decision record with the rule fired and every version used; read-only on source systems; retention per policy (90 days in Phase 1) |
| Explainability / Traceability | Evidence used, model/prompt version, sources, tools/actions, approvals applied — operational provenance, not model chain-of-thought |

# 6. Stage 5 — Independent AI Audit

| Item | Rule |
|---|---|
| Who | A model separate from the builder, plus deterministic tests, predefined criteria and human oversight |
| Inputs | Specification, audit specification, session commits, test and evaluation summaries, `build_phase_checklist.md`; prepared as set in the audit specification (git diff scoped to the session's commits; raw traces only when a specific failure needs them) |
| Dimensions | 11, with illustrative weights totalling 100 (`sprint_spec_audit_template.md`) |
| Pass rule | Score ≥ 85 AND mandatory minimums (Security, Privacy, AI Safety, applicable Regulatory Controls) AND zero unresolved Critical findings; a high score never offsets a critical failure |
| Output | PASS / PASS WITH CONDITIONS / FAIL in `<SprintID>_audit_report.md` |
| Gate | G5 |

# 7. Stage 6 — Development Quality Gate

Decides on evidence, not solely on an AI opinion. Conditions:
- Sprint specification satisfied
- Unit, integration and functional tests passed
- AI evaluation thresholds passed
- Security, privacy, governance and Responsible AI controls passed
- Explainability/traceability evidence and required observability present
- Audit passed, or approved conditions resolved

A sprint is done when it meets `definition_of_done.md`.

# 8. Stage 7 — Sprint Retrospective

Held after G6 and before the next sprint's Stage 1. Captures process learning that audit scores miss; lessons go to `lessons_learned_register.md`.

**Artifact:** `<SprintID>_retrospective.md`
**Participants:** architect or solution architect, session-planner owner, coding-agent operator, evaluation owner, independent reviewer (or delegate).

| Dimension | Question |
|---|---|
| Specification quality | Were the sprint and audit specifications sufficient, or did scope/acceptance criteria change mid-sprint? |
| Agent performance | Where did the coding agent deviate from the approved PLAN? Did the CONCUR gate catch it? |
| Review gates | Were architect/solution-architect concurrence points effective, or bottlenecks/rubber-stamped? |
| Evaluation coverage | Did the evaluation harness catch issues that the independent audit later found? If not, why? |
| Audit findings | Which findings were foreseeable at specification time versus only visible after implementation? |
| Rework | What remediation was required, and what was the cost/cycle-time of Fail -> Remediation -> Re-audit? |

# 9. Stage 8 — Handshake

Closes the sprint after G7. Every item of sprint work is either confirmed done, or listed as handed off to the next sprint. The next sprint's G0 waits for G8.

# 10. Independent Audit Report

**Artifact:** `<SprintID>_audit_report.md` — consumed by Stage 6. Never edited after issue; corrections are new entries cross-referenced in the change log.

**Contents:** metadata (Sprint ID, session IDs, auditor model/version, date, inputs); score by dimension; critical-control status, pass/fail; findings register; outcome with conditions listed; sign-off by the independent reviewer and, where required, a human approver.

| Finding field | Content |
|---|---|
| Finding ID | Unique; referenced from the change log and Lessons Learned Register |
| Severity | Critical / High / Medium / Low |
| Dimension | One of the eleven audit dimensions |
| Description | What was found and why it matters |
| Evidence Reference | Commit, test/evaluation result, log or trace |
| Remediation Required | Action to close it |
| Status | Open / Remediated / Accepted Risk |
