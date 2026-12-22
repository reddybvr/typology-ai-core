# Lessons Learned Register

**Project:** Typology AI Core
**Version:** 1.3
**Last updated:** 2026-12-20
**Owner:** PM / Engineering Lead

Kept across sprints, not reset per sprint. Fed by retrospective findings (Stage 7, [`14_sprint_retrospective_template.md`](14_sprint_retrospective_template.md)), milestone retrospectives (G1 Vision Decoupling Retrospective) and recurring audit findings ([`13_sprint_audit_report_template.md`](../auditor/13_sprint_audit_report_template.md)). Reviewed at the start of each sprint's Stage 1 (Development Specification), so lessons are applied forward.

**Lesson IDs:** prefixed with the milestone or sprint in which the lesson was identified, followed by the lesson number used in its source — e.g. `M0-L1` (G1 Vision Decoupling Retrospective §M0, lesson L1) or `P1-M1-S01-L1` (P1-M1-S01 retrospective, lesson L1). IDs are never reused or renumbered.

---

## Categories

Change only by updating this file.

| Category | Example trigger | Feeds back into |
|---|---|---|
| Specification gap | Ambiguous or incomplete acceptance criteria | Stage 1 — Development Specification |
| Planning gap | Session boundaries did not match dependencies | Stage 2 — Session / WBS Planning |
| Agent behaviour | Correct code, wrong trajectory or tool use | Stage 3 — PLAN / CONCUR |
| Evaluation gap | Harness missed what the audit caught | Stage 4 — AI-Specific Evaluation |
| Recurring audit finding | Same finding across sprints | Audit dimensions and weights |
| Governance / guardrail gap | Guardrail, leakage or injection control missing or ineffective | Build-phase checklist |

---

## Register

| # | Date / sprint identified | Category | Root cause | Corrective action | Stage or artifact updated |
|---|---|---|---|---|---|
| M0-L1 | 2026-11-26 / M0 (G1 Vision Decoupling Retrospective §M0, L1) | Governance / guardrail gap | Milestone M0 was defined and marked Complete in the same edit, by one person holding two roles (Reviewer, Engineering Lead); no maker-checker on a milestone | Every milestone close needs a named second, independent approver. **Note 2026-12-18:** in the Phase 1 build one person holds all sign-off roles — accepted risk with compensating controls (16_PM-Context §2); independent human review restored before validation on real alerts | G1 Vision Decoupling Retrospective sign-off table; comprehension grid Part 3 sign-off from P1-M1-S01 onward; 16_PM-Context §2 |
| M0-L2 | 2026-11-26 / M0 (G1 Vision Decoupling Retrospective §M0, L2) | Specification gap | Five documents cited a source document that does not exist, possibly introduced during AI-assisted drafting; an auditor would treat a reference to missing evidence as an integrity issue | Every cited source must exist and be checkable in the repository or the project before upload; checked at G1 | Stage 1 specifications; G1 review |
| M0-L3 | 2026-11-26 / M0 (G1 Vision Decoupling Retrospective §M0, L3) | Specification gap | A status ("Complete") was entered in the column meant for the concurrence level, hiding who must approve | Keep status and approver in separate fields | 03_MVP-build §4 milestone table; G1 Vision Decoupling Retrospective milestone status table |
