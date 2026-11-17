# Sprint Retrospective — Template

**Project:** Typology AI Core
**Artifact name per sprint:** `sprint_<ID>_retrospective.md` (AI SDLC §11)
**Used:** after the Development Quality Gate decision (Stage 6) and before the next sprint's Development Specification (Stage 1). Required for Gate G7 — Sprint close (AI SDLC §16).
**Template version:** 2.0
**Last updated:** 2026-11-16

The retrospective captures process and behavioral learning that audit scores alone do not surface, and feeds directly into the Lessons Learned Register (AI SDLC §11, §14).

*CRITICAL MANDATE: Apply the strict ISO-8601 UTC timestamp format `[YYYY-MM-DDTHH:MM:SSZ]` to every entry header below, so entries parse in linear order across sprints.*

---

## Sprint metadata

*   **Sprint ID:**
*   **Milestone (MVP-build §4):**
*   **Quality Gate outcome (Stage 6) and date:**
*   **Audit report:** `sprint_<ID>_audit_report.md`
*   **Change log:** `sprint_<ID>_changelog.md`
*   **Retrospective date:**

**Participants (AI SDLC §11)**

*   **Architect or solution architect:**
*   **Session-planner owner:**
*   **Coding-agent operator:**
*   **Evaluation owner:**
*   **Independent reviewer (or delegate):**

---

## Part 1 — Retrospective questions (AI SDLC §11)

[Template Entry Form] — copy the block below once per dimension and fill it in.

```markdown
## [YYYY-MM-DDTHH:MM:SSZ] — [Dimension name]
*   **Author:** [Role / Name of whoever is answering]
*   **Question:** [The dimension's question — see list below]
*   **Answer:**
    *   [Finding 1]
    *   [Finding 2]
*   **Evidence:** [Audit Finding ID, change log entry, session reference]
---
```

Dimensions to cover, one entry each:

1.  **Specification quality** — Were the sprint and audit specifications sufficient, or did scope/acceptance criteria change mid-sprint?
2.  **Agent performance** — Where did the coding agent deviate from the approved PLAN? Did the CONCUR gate catch it?
3.  **Human gates** — Were architect/solution-architect concurrence points effective, or bottlenecks/rubber-stamped?
4.  **Evaluation coverage** — Did the evaluation harness catch issues that the independent audit later found? If not, why?
5.  **Audit findings** — Which findings were foreseeable at specification time versus only visible after implementation?
6.  **Rework** — What remediation was required, and what was the cost/cycle-time of Fail → Remediation → Re-audit?

---

## Part 2 — Lessons for the Lessons Learned Register (AI SDLC §14)

Each lesson entry below is copied into [`15_lessons_learned_register.md`](15_lessons_learned_register.md), which is maintained across sprints and reviewed at the start of the next sprint's Stage 1.

```markdown
## [YYYY-MM-DDTHH:MM:SSZ] — Lesson L[n]: [Short descriptive title]
*   **Author:** [Role / Name who identified the lesson]
*   **Category:** [Specification gap / Planning gap / Agent behavior / Evaluation gap / Recurring audit finding / Governance / guardrail gap]
*   **Root cause:**
    *   [Detailed root cause]
*   **Corrective action:**
    *   [Action 1]
    *   [Action 2]
*   **Impact Verification:** [Stage or artifact updated, and how the correction will be checked next sprint]
---
```

---

## Part 3 — Sprint close checks (Gate G7, AI SDLC §16)

*   **Retrospective held (this document):** [Yes / No]
*   **Lessons logged in the Lessons Learned Register:** [Yes / No]
*   **Change log reconciled (AI SDLC §12):** [Yes / No]
*   **PM (G7 approver):** [Name] — [Date]
