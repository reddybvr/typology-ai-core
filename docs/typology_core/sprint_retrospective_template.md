# Sprint Retrospective — Template

**Project:** Typology AI Core
**Artifact name per sprint:** `sprint_<ID>_retrospective.md` (AI SDLC §11)
**Used:** after the Development Quality Gate decision (Stage 6) and before the next sprint's Development Specification (Stage 1). Required for Gate G7 — Sprint close (AI SDLC §16).
**Template version:** 1.0
**Last updated:** 2026-11-07

The retrospective captures process and behavioral learning that audit scores alone do not surface, and feeds directly into the Lessons Learned Register (AI SDLC §11, §14).

---

## Header

| Field | Entry |
| :--- | :--- |
| Sprint ID | |
| Milestone (MVP-build §4) | |
| Quality Gate outcome (Stage 6) and date | |
| Audit report | `sprint_<ID>_audit_report.md` |
| Change log | `sprint_<ID>_changelog.md` |
| Retrospective date | |

**Participants (AI SDLC §11)**

| Role | Name |
| :--- | :--- |
| Architect or solution architect | |
| Session-planner owner | |
| Coding-agent operator | |
| Evaluation owner | |
| Independent reviewer (or delegate) | |

---

## Part 1 — Retrospective questions (AI SDLC §11)

| Dimension | Question | Answer | Evidence (audit Finding ID, change log entry, session) |
| :--- | :--- | :--- | :--- |
| Specification quality | Were the sprint and audit specifications sufficient, or did scope/acceptance criteria change mid-sprint? | | |
| Agent performance | Where did the coding agent deviate from the approved PLAN? Did the CONCUR gate catch it? | | |
| Human gates | Were architect/solution-architect concurrence points effective, or bottlenecks/rubber-stamped? | | |
| Evaluation coverage | Did the evaluation harness catch issues that the independent audit later found? If not, why? | | |
| Audit findings | Which findings were foreseeable at specification time versus only visible after implementation? | | |
| Rework | What remediation was required, and what was the cost/cycle-time of Fail → Remediation → Re-audit? | | |

---

## Part 2 — Lessons for the Lessons Learned Register (AI SDLC §14)

Each lesson is copied into `lessons_learned_register.md`, which is maintained across sprints and reviewed at the start of the next sprint's Stage 1.

| # | Date / sprint identified | Category | Root cause | Corrective action | Stage or artifact updated |
| :--- | :--- | :--- | :--- | :--- | :--- |
| L1 | | | | | |
| L2 | | | | | |

**Categories (AI SDLC §14):** Specification gap · Planning gap · Agent behavior · Evaluation gap · Recurring audit finding · Governance / guardrail gap

---

## Part 3 — Sprint close checks (Gate G7, AI SDLC §16)

| Check | Yes / No |
| :--- | :--- |
| Retrospective held (this document) | |
| Lessons logged in the Lessons Learned Register | |
| Change log reconciled (AI SDLC §12) | |

| Role | Name | Date |
| :--- | :--- | :--- |
| PM (G7 approver) | | |
