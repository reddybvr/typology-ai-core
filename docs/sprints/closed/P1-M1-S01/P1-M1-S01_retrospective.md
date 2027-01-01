# P1-M1-S01 — Sprint Retrospective

**Project:** Typology AI Core
**Template:** 14_sprint_retrospective_template.md (v2.0)
**Version:** 1.0
**Last updated:** 2026-12-31

**Changes in v1.0 (2026-12-31):** approved at G7; Part 3 signed.

**Changes in v0.3 (2026-12-31):** lesson L1 retitled and its corrective action changed to match the replacement of compensating control (2) by a review note (16_PM-Context §2, 2026-12-31). Part 3 G7 sign-off no longer needs a different day; it needs a review note.

**Changes in v0.2 (2026-12-31):** lesson L4 category changed from "Recurring audit finding" to "Governance / guardrail gap" (it occurred in one sprint only).
**Status:** Approved (G7), 2026-12-31

---

## Sprint metadata

*   **Sprint ID:** P1-M1-S01
*   **Milestone (MVP-build §4):** M1 — Evaluation Harness First
*   **Quality Gate outcome (Stage 6) and date:** PASS, 2026-12-28 (`P1-M1-S01_changelog.md` 2026-12-28T23:59:00Z, corrected 2026-12-29T00:05:00Z)
*   **Audit report:** `P1-M1-S01_audit_report.md` — PASS WITH CONDITIONS, 98/100 (Gemini, 2026-12-26; human approver signed 2026-12-28)
*   **Change log:** `P1-M1-S01_changelog.md` v1.10
*   **Retrospective date:** 2026-12-30 (draft); held on sign-off

**Participants (AI SDLC §11)** — single-person sign-off, accepted risk (16_PM-Context §2)

*   **Architect or solution architect:** Engineering Lead (reddybvr); draft prepared by the strategic AI (Claude)
*   **Session-planner owner:** Google AI (Stage 2); plan approved by the Engineering Lead (G2)
*   **Coding-agent operator:** Engineering Lead (Claude Code in the IDE)
*   **Evaluation owner:** Engineering Lead
*   **Independent reviewer (or delegate):** Gemini, via the G5 audit report (not a live participant)

---

## Part 1 — Retrospective questions (AI SDLC §11)

## [2026-12-30T23:50:00Z] — Specification quality
*   **Author:** Strategic AI (Claude), for review by the Engineering Lead
*   **Question:** Were the sprint and audit specifications sufficient, or did scope/acceptance criteria change mid-sprint?
*   **Answer:**
    *   Scope and acceptance criteria held: no criterion, weight, threshold or ruleset value changed after G1 (changelog 2026-12-22T18:35:00Z onward).
    *   Before G1 the spec went through seven drafts (v0.1–v0.7), mostly reference and wording corrections: sprint-ID rename, folder path, sign-off model, version headers.
    *   Two gaps were in the documents from the start: (a) spec criterion 6 required an AML SME self-check on a different day, but audit payload block 2.9 called it "optional"; (b) spec Part 4.5's "Stage 1 self-check" did not say it was done by the strategic AI, not the AML SME. Together these led to finding F05.
*   **Evidence:** Spec v0.1–v1.0 change notes; G5 finding P1-M1-S01-F05; changelog 2026-12-28T23:50:00Z item (2)
---

## [2026-12-30T23:50:01Z] — Agent performance
*   **Author:** Strategic AI (Claude), for review by the Engineering Lead
*   **Question:** Where did the coding agent deviate from the approved PLAN? Did the CONCUR gate catch it?
*   **Answer:**
    *   No deviation is recorded: each session built only its registry-listed scope and files (G6 entry, step 3); `ruff` clean and `pytest` 35/35 at completion (step 4).
    *   Session 1 (2026-12-23) ran before the Session Register existed (created 2026-12-25), so its PLAN and CONCUR were never recorded in advance. It was Auto-approved scope with no schema, PII or security impact.
    *   CONCUR was recorded for Standard sessions 2 and 4 only after CLAUDE.md §5 required it (2026-12-25).
*   **Evidence:** Changelog PM02 (2026-12-28T00:00:02Z); G6 entry steps 2–4; CLAUDE.md change 2026-12-25T00:00:01Z
---

## [2026-12-30T23:50:02Z] — Human gates
*   **Author:** Strategic AI (Claude), for review by the Engineering Lead
*   **Question:** Were architect/solution-architect concurrence points effective, or bottlenecks/rubber-stamped?
*   **Answer:**
    *   Four of seven gates so far broke compensating control (2) (gate signed on a different day from the work): G1 same day (2026-12-22), G2 late (2026-12-28, after Session 1 and after G5), G4 same day (2026-12-26), G6 same day (2026-12-28). All are disclosed in the changelog; none involved schema, PII, security or guardrail impact.
    *   With one person holding every role, the gates mostly recorded decisions after the fact rather than stopping work before it. The independent checks that worked were the G5 auditor's 20/20 label re-derivation and the PM's own review questions.
*   **Evidence:** Changelog 2026-12-22T18:35:00Z, 2026-12-28T23:50:00Z item (4), 2026-12-28T23:55:00Z, 2026-12-29T00:05:00Z; 16_PM-Context §2
---

## [2026-12-30T23:50:03Z] — Evaluation coverage
*   **Author:** Strategic AI (Claude), for review by the Engineering Lead
*   **Question:** Did the evaluation harness catch issues that the independent audit later found? If not, why?
*   **Answer:**
    *   The validator and unit tests covered every data criterion (1–5, 7, 11): validator run PASS, 35/35 tests.
    *   The audit's one open finding (F05) was a process-evidence gap, not a data error, so no automated check could catch it. The build-phase checklist (G4) did not ask for it either.
*   **Evidence:** `P1-M1-S01_validator_run.md`; `P1-M1-S01_build_phase_checklist.md`; G5 finding F05
---

## [2026-12-30T23:50:04Z] — Audit findings
*   **Author:** Strategic AI (Claude), for review by the Engineering Lead
*   **Question:** Which findings were foreseeable at specification time versus only visible after implementation?
*   **Answer:**
    *   All of them were foreseeable. Dry-run F01–F04 (file path, PR, PII record, commit naming) and G5 F05 (self-check evidence) are evidence and process gaps, not build faults. Each could have been caught by checking the spec's "How it will be verified" column against the evidence actually planned.
    *   The first G5 report missed F05 and was reissued after the PM queried criterion 6; the first version was not kept.
    *   Dry-run IDs were reused in the real report, which caused an ID collision (resolved with the PM01/PM02 series).
*   **Evidence:** Audit report §5; changelog 2026-12-28T23:50:00Z items (1) and (2)
---

## [2026-12-30T23:50:05Z] — Rework
*   **Author:** Strategic AI (Claude), for review by the Engineering Lead
*   **Question:** What remediation was required, and what was the cost/cycle-time of Fail → Remediation → Re-audit?
*   **Answer:**
    *   No FAIL and no re-audit. One condition (F05) was remediated in two days (G5 2026-12-26 → self-check 2026-12-28).
    *   The larger cost was documentation rework: from 2026-12-28 to 2026-12-29 the changelog went from v1.5 to v1.10, mostly correction entries for wording, IDs and gate timing, with several commit-and-sync cycles between the repo and the KB.
*   **Evidence:** Changelog v1.5–v1.10; `P1-M1-S01_label_selfcheck.md`
---

## Part 2 — Lessons for the Lessons Learned Register (AI SDLC §14)

## [2026-12-30T23:51:00Z] — Lesson P1-M1-S01-L1: Replace the different-day sign-off rule with a review note
*   **Author:** Strategic AI (Claude), for review by the Engineering Lead
*   **Category:** Governance / guardrail gap
*   **Root cause:**
    *   Under single-person sign-off, compensating control (2) (gate signed on a different day from the work) was broken at four gates. A waiting day per gate is not workable for one person, and a date alone does not show that a review happened.
*   **Corrective action:**
    *   Control (2) replaced (16_PM-Context §2, 2026-12-31): each gate sign-off carries a one-line review note stating what was checked and what was found.
    *   The Session Register still records a planned date per gate, so a late gate (as G2 was) is visible at the time.
*   **Impact Verification:** Every gate sign-off in the next sprint has a review note.
---

## [2026-12-30T23:51:01Z] — Lesson P1-M1-S01-L2: Approve the Session Register before Session 1
*   **Author:** Strategic AI (Claude), for review by the Engineering Lead
*   **Category:** Planning gap
*   **Root cause:**
    *   Session 1 ran on 2026-12-23; the register was created on 2026-12-25 and G2 was signed on 2026-12-28 (PM02).
*   **Corrective action:**
    *   No coding session starts until the Session Register exists, is committed and G2 is signed.
*   **Impact Verification:** Next sprint: the G2 sign-off date is earlier than the first `S1` commit date.
---

## [2026-12-30T23:51:02Z] — Lesson P1-M1-S01-L3: Keep every version of the audit report
*   **Author:** Strategic AI (Claude), for review by the Engineering Lead
*   **Category:** Governance / guardrail gap
*   **Root cause:**
    *   The auditor reissued the G5 report after the PM's query, and the first version was overwritten, against 06_AI_SDLC §10 ("not edited once issued").
*   **Corrective action:**
    *   Save each auditor output as issued (e.g. `P1-M1-S01_audit_report_v1.md`) before asking follow-up questions; a reissue is a new file plus a changelog entry.
*   **Impact Verification:** Next sprint's evidence folder holds every issued report version.
---

## [2026-12-30T23:51:03Z] — Lesson P1-M1-S01-L4: Separate ID series for dry-run, audit and PM findings
*   **Author:** Strategic AI (Claude), for review by the Engineering Lead
*   **Category:** Governance / guardrail gap
*   **Root cause:**
    *   Dry-run finding IDs (F01–F07) were reused by the real G5 audit, and a PM-raised item was renumbered, so one ID meant two things.
*   **Corrective action:**
    *   Use `DR-Fnn` for dry runs, `Fnn` for the G5 auditor and `PMnn` for PM-raised findings; never reuse a number. Add this rule to the M1 audit payload template (§5).
*   **Impact Verification:** Next sprint's audit payload and changelog use the three series with no collision.
---

## [2026-12-30T23:51:04Z] — Lesson P1-M1-S01-L5: Payload verification must match the spec's
*   **Author:** Strategic AI (Claude), for review by the Engineering Lead
*   **Category:** Specification gap
*   **Root cause:**
    *   Spec criterion 6 required an AML SME self-check, but payload block 2.9 marked it "optional", and the spec did not say who did the Stage 1 self-check (it was the strategic AI). This led to F05.
*   **Corrective action:**
    *   At G1, check that every "How it will be verified" item in the spec maps to a required (not optional) payload block and to a planned evidence file, with the role that produces it named.
    *   Correct block 2.9 in `M1_audit_payload_template.md`.
*   **Impact Verification:** Next sprint's G1 review includes the spec-to-payload mapping; no payload block is optional where the spec requires the evidence.
---

## Part 3 — Sprint close checks (Gate G7, AI SDLC §16)

*   **Retrospective held (this document):** Yes, on approval of this draft
*   **Lessons logged in the Lessons Learned Register:** Yes — L1–L5 added in `15_lessons_learned_register.md` v1.4 (2026-12-31)
*   **Change log reconciled (AI SDLC §12):** Yes — v1.10; no open items. Add a G7 entry when this is signed.
*   **PM (G7 approver):** reddybvr — 2026-12-31
*   **Review note (16_PM-Context §2, control (2)):** Part 1 answers checked against the cited changelog v1.10 entries; L1–L5 match register v1.4; changelog has no open items. No gaps.
