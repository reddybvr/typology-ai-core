# Lessons Learned Register

**Project:** Typology AI Core
**Version:** 1.4
**Last updated:** 2026-12-31
**Owner:** PM / Engineering Lead

Kept across sprints, not reset per sprint. Fed by retrospective findings (Stage 7, [`14_sprint_retrospective_template.md`](14_sprint_retrospective_template.md)), milestone retrospectives (G1 Vision Decoupling Retrospective) and recurring audit findings ([`13_sprint_audit_report_template.md`](../auditor/13_sprint_audit_report_template.md)). Reviewed at the start of each sprint's Stage 1 (Development Specification), so lessons are applied forward.

**Lesson IDs:** prefixed with the milestone or sprint in which the lesson was identified, followed by the lesson number used in its source — e.g. `M0-L1` (G1 Vision Decoupling Retrospective §M0, lesson L1) or `P1-M1-S01-L1` (P1-M1-S01 retrospective, lesson L1). IDs are never reused or renumbered.

**Changes in v1.4 (2026-12-31):** added P1-M1-S01-L1 to L5 from `P1-M1-S01_retrospective.md` Part 2 (G7); L1's corrective action reflects the control (2) change in 16_PM-Context §2 (2026-12-31).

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
| P1-M1-S01-L1 | 2026-12-30 / P1-M1-S01 (retrospective Part 2, L1) | Governance / guardrail gap | Under single-person sign-off, compensating control (2) — gate signed on a different day from the work — was broken at four gates (G1, G4, G6 same day; G2 late) because no sign-off dates were planned | Control (2) replaced (16_PM-Context §2, 2026-12-31): each gate sign-off carries a one-line review note (what was checked, what was found) instead of a different-day wait. The Session Register still records a planned date per gate, so a late gate (as G2 was) is visible at the time | 16_PM-Context §2; gate sign-off tables; Session Register (Stage 2, G2). Check: every sign-off in the next sprint has a review note |
| P1-M1-S01-L2 | 2026-12-30 / P1-M1-S01 (retrospective Part 2, L2) | Planning gap | Session 1 ran on 2026-12-23; the Session Register was created on 2026-12-25 and G2 signed on 2026-12-28 (changelog PM02) | No coding session starts until the Session Register exists, is committed and G2 is signed | CLAUDE.md §5; Session Register. Check: next sprint's G2 sign-off date is earlier than its first `S1` commit |
| P1-M1-S01-L3 | 2026-12-30 / P1-M1-S01 (retrospective Part 2, L3) | Governance / guardrail gap | The auditor reissued the G5 report after the PM's query and the first version was overwritten, against 06_AI_SDLC §10 ("not edited once issued") | Save each auditor output as issued (e.g. `<SprintID>_audit_report_v1.md`) before asking follow-up questions; a reissue is a new file plus a changelog entry | M1 audit payload template §5; sprint evidence folder. Check: next sprint's evidence folder holds every issued report version |
| P1-M1-S01-L4 | 2026-12-30 / P1-M1-S01 (retrospective Part 2, L4) | Governance / guardrail gap | Dry-run finding IDs (F01–F07) were reused by the real G5 audit, and a PM-raised item was renumbered, so one ID meant two things | Three separate series, never reused: `DR-Fnn` (dry run), `Fnn` (G5 auditor), `PMnn` (PM-raised) | M1 audit payload template §5; 12_sprint_changelog_template. Check: next sprint's payload and changelog use the three series with no collision |
| P1-M1-S01-L5 | 2026-12-30 / P1-M1-S01 (retrospective Part 2, L5) | Specification gap | Spec criterion 6 required an AML SME self-check, but audit payload block 2.9 marked it "optional", and the spec did not say who did the Stage 1 self-check (the strategic AI); this led to G5 finding F05 | At G1, map every "How it will be verified" item in the spec to a required (not optional) payload block and a planned evidence file, naming the role that produces it; make block 2.9 required in the payload template | Stage 1 specifications; G1 review; M1 audit payload template block 2.9. Check: next sprint's G1 review includes the spec-to-payload mapping |
