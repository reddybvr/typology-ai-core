# P1-M1-S01 — Sprint Change Log

**Template:** 12_sprint_changelog_template.md (v2.0)
**Version:** 1.12
**Last updated:** 2026-12-31

Records changes after approval (G0 for the comprehension grid, G1 for the specification and audit specification) and process notes that bear on this sprint's audit. Entries are in time order (UTC). Entries are never edited after they are written; a correction is a new entry.

---

## Sprint metadata

*   **Sprint ID:** P1-M1-S01
*   **Milestone (MVP-build §4):** M1 — Evaluation Harness First
*   **Change log owner:** PM / Engineering Lead (single-person sign-off, accepted risk, 16_PM-Context §2)

---

## Change log entries

## [2026-12-19T19:13:56Z] — Commit naming (process note)
*   **Item changed:** Commit history (no change made; note only)
*   **Description:** Finding P1-M1-S01-F04 (audit dry-run, commit naming). Commits `ba0728d` and `68aa7fc` (merged through PR #3, merge commit `5baaceefb7ba2594e566a32aa35edd156ae2c801`) were made before the `<SprintID> S0 T0:` convention existed. History is not rewritten; both commits are in audit scope (audit payload block 2.3). CLAUDE.md §6 to be updated by the Engineering Lead with: "Commits outside a coding session use S0 T0 (e.g. `P1-M1-S01 S0 T0: ...`)." Timestamp is the PR #3 merge time.
*   **Reason:** Keep the audit trail reconcilable without rewriting history (06_AI_SDLC §12).
*   **Approved by:** reddybvr — PM / Engineering Lead
*   **Related Session/Task:** S0 T0
---

## [2026-12-21T00:00:00Z] — Golden data location (F01)
*   **Item changed:** Golden data file location; evidence records `P1-M1-S01_golden_v1_pr.md`, `P1-M1-S01_pii_review.md`
*   **Description:** Finding P1-M1-S01-F01 (audit dry-run) closed. The AML SME moved `golden_v1.csv` from `evaluation/golden_v1/v1/` to `evaluation/golden/v1/` (commit `6d1550f`), matching spec Part 4.1. File content unchanged (SHA-256 `68550b724570d972cf708721f6ad8b707a15cac5f1ec98fcbe493a1665ebcb02`). Evidence records updated to the new path. Time of day not recorded; the commit time of `6d1550f` is authoritative.
*   **Reason:** The file path did not match the specification.
*   **Approved by:** reddybvr — PM / Engineering Lead and AML SME
*   **Related Session/Task:** S0 T0
---

## [2026-12-21T00:00:01Z] — ADR-001 approval wording
*   **Item changed:** Sprint specification criterion 10; audit specification dimension 05
*   **Description:** ADR-001 v0.3 approved by the Engineering Lead (single-person sign-off, 2026-12-21). The stale "independent co-signer" wording was replaced with "single-person sign-off, accepted risk, 16_PM-Context §2 — no independent co-signer". Made before G1; logged for traceability. Time of day not recorded.
*   **Reason:** Align with the sign-off model decided on 2026-12-18 (16_PM-Context §2).
*   **Approved by:** reddybvr — PM / Engineering Lead
*   **Related Session/Task:** S0 T0
---

## [2026-12-22T15:00:00Z] — Post-G0 comprehension grid corrections (v1.1)
*   **Item changed:** `P1-M1-S01_comprehension_grid.md` v1.0 → v1.1
*   **Description:** Reference corrections after G0: R1 records the branch flow (PR #3 `feature-repo-structure` → `develop`, 2026-12-19; PR #4 `feature-repo-structure` → `master`, merge commit `db8c8f6a81b50bef55093cc9896e8eadbdc584bc`, 2026-12-22) and the file move (`6d1550f`); R3, R4, R6 and U8 versions updated; R8 branch-protection date corrected to 2026-12-18; U5 label-column list aligned with spec Part 4.2; G6 row corrected (one file split at load, not `labels.csv`); U11 aligned with the ADR-001 approval. No readiness check or decision changed; the G0 outcome stands.
*   **Reason:** The signed grid had stale versions and two statements that contradicted spec Part 4.2 and guardrail #6 wording.
*   **Approved by:** reddybvr — PM / Engineering Lead (v1.1 review row, grid Part 3)
*   **Related Session/Task:** S0 T0
---

## [2026-12-22T15:00:01Z] — Pre-G1 document alignment
*   **Item changed:** `P1-M1-S01_spec.md` v0.7; `P1-M1-S01_spec_audit.md` v0.6; `P1-M1-S01_audit_payload.md` v0.5
*   **Description:** Spec: version header corrected, v0.5 note wording fixed ("from P1-S01 to P1-M1-S01"), repo-structure-proposal reference updated to v0.6. Audit spec: version bumped for the dimension 05 change; references updated to ADR-001 v0.3 and repo-structure-proposal v0.6. Audit payload: source versions, dimension 05, commit pattern `P1-M1-S01 S<n> T<n>` and the two-PR branch flow updated. No acceptance criterion, weight or threshold changed. Made before G1; logged for traceability.
*   **Reason:** Keep the specification, audit specification and auditor payload consistent before G1 sign-off.
*   **Approved by:** reddybvr — PM / Engineering Lead
*   **Related Session/Task:** S0 T0
---

## [2026-12-22T18:30:00Z] — Branch-protection date (correction)
*   **Item changed:** Record of when the `master` branch-protection setting took effect (no document text changed)
*   **Description:** The setting "PR required, 0 approvals" was decided on 2026-12-18 (16_PM-Context §2) but applied on 2026-12-22, before PR #4 was merged (`P1-M1-S01/evidence/P1-M1-S01_golden_v1_pr.md`). Spec criterion 9 and grid R2 and R8 give 2026-12-18; read that as the decision date. A pull request was required for both PR #3 and PR #4, so criterion 9 (golden file merged only through a pull request) is unaffected. Recorded in 16_PM-Context v2.0 change log.
*   **Reason:** Make the stated date match the evidence, so the audit trail is consistent (06_AI_SDLC §12).
*   **Approved by:** reddybvr — PM / Engineering Lead
*   **Related Session/Task:** S0 T0
---

## [2026-12-22T18:35:00Z] — G1 passed; same-day signing exception
*   **Item changed:** `P1-M1-S01_spec.md` v0.7 → v1.0; `P1-M1-S01_spec_audit.md` v0.6 → v1.0 (approved); `P1-M1-S01_comprehension_grid.md` v1.1 → v1.2 (v1.1 review row signed; R3, R4, U8 point to the approved versions)
*   **Description:** G1 signed by the Engineering Lead and AML SME (single-person sign-off) on 2026-12-22. **Exception to compensating control (2)** (16_PM-Context §2, "each gate is signed on a different day from the work it approves"): spec v0.7 and audit spec v0.6 were edited on the same day. Those edits were reference and wording corrections only (version headers, document versions cited, ADR-001 approval wording); no acceptance criterion, dimension, weight, threshold or ruleset value changed. The substance being approved was written between 2026-12-17 and 2026-12-21. From this point the specification and audit specification are fixed; any change is a new entry here.
*   **Reason:** The PM / Engineering Lead chose to sign G1 on 2026-12-22 rather than wait a day; the exception is recorded so the auditor can assess it.
*   **Approved by:** reddybvr — PM / Engineering Lead and AML SME
*   **Related Session/Task:** S0 T0
---

## [2026-12-25T00:00:00Z] — Commit naming convention added to CLAUDE.md (F04 closed)
*   **Item changed:** `CLAUDE.md` §6 (Commit message format)
*   **Description:** Finding P1-M1-S01-F04 closed. The Engineering Lead added the promised sentence to CLAUDE.md §6: "Commits outside a coding session use S0 T0 (e.g. `P1-M1-S01 S0 T0: ...`)." §6 also now uses the current Sprint ID format (`P<phase>-M<milestone>-S<sprint>`, restarting at S01 each milestone), matching 16_PM-Context's 2026-12-20 Sprint ID change — CLAUDE.md had not been updated with that change until now. No commit history rewritten; `ba0728d` and `68aa7fc` remain documented exceptions (see the 2026-12-19T19:13:56Z entry above). Time of day not recorded.
*   **Reason:** Close the open promise from the F04 process note so CLAUDE.md matches actual commit practice and the audit trail has no outstanding items.
*   **Approved by:** reddybvr — PM / Engineering Lead
*   **Related Session/Task:** S0 T0
---

## [2026-12-25T00:00:01Z] — CONCUR evidence requirement added to CLAUDE.md (process note)
*   **Item changed:** `CLAUDE.md` §5 (How a session runs), step 2 (CONCUR)
*   **Description:** PM review of 07_stage_gates_and_remediation.md's G3 gate ("CONCUR given" must be evidenced, outcome noted in the Session Register) found that CLAUDE.md §5 described the CONCUR step without requiring any record of it. The Engineering Lead added: "Record the CONCUR (approver, date, approved plan) in the Session Register before ACT." No prior sprint session ran without this wording; raised and fixed directly against CLAUDE.md, not through the sprint's formal findings register. Time of day not recorded.
*   **Reason:** Align CLAUDE.md with the G3 evidence requirement so a session's CONCUR step always leaves a traceable record.
*   **Approved by:** reddybvr — PM / Engineering Lead
*   **Related Session/Task:** S0 T0
---

## [2026-12-26T00:00:00Z] — G4 passed; build-phase checklist filled and approved
*   **Item changed:** `P1-M1-S01_build_phase_checklist.md` (new, `evidence/`)
*   **Description:** Gate G4 (Stage 4 — AI-Specific Evaluation, 06_AI_SDLC §5) passed. All 5 WBS items (Stage 3) were already Done; the remaining G4 requirement was a filled `09_build_phase_checklist.md` for this sprint, which did not exist yet. Drafted against this sprint's actual scope (a golden-data validator; no agent, LLM or pipeline exists in Milestone 1 yet): 4 of 15 items marked Complete with evidence (ruleset/dataset versioning; PII review and evidence non-leakage; the harness's existing injection case `G-020`), 11 marked N/A with reasons, mirroring how the spec audit's own mandatory controls table (Part 2) already treats "no pipeline exists" items. Reviewed and approved by the Evaluation owner. Time of day not recorded.
*   **Reason:** `09_build_phase_checklist.md` must be complete before the Stage 5 audit (07_stage_gates, G4 row); no item may be left blank.
*   **Approved by:** reddybvr — Evaluation owner (PM / Engineering Lead, single-person sign-off, 16_PM-Context §2)
*   **Related Session/Task:** S0 T0
---

## [2026-12-28T00:00:00Z] — AML SME label self-check recorded (F06 closed)
*   **Item changed:** `evidence/P1-M1-S01_label_selfcheck.md` (new, `evidence/`)
*   **Description:** Finding P1-M1-S01-F06 closed. Spec acceptance criterion 6 requires an AML SME self-check of the 20 golden labels recorded on a different day from authoring, in addition to the G5 auditor's independent re-derivation. The only prior self-check was recorded in the comprehension grid's U7 row on 2026-12-17, the same day as authoring — not a separate day as the criterion requires. This gap was disclosed (not fabricated) in the audit payload block 2.9 and was not addressed by the G5 audit report dated 2026-12-26. The AML SME re-checked all 20 rows against Ruleset v0.1 on 2026-12-28 and recorded 0 discrepancies, independently confirming the G5 auditor's dimension 08 result. Raised by the architect's review of the G5 audit report; this entry and the new evidence record are the architect-suggested remediation (Option A: self-check now, no change to the approved spec). **Numbering note:** this finding was first drafted as "F05"; renumbered to F06 before publication because F05 was already in use (see the 2026-12-28T00:00:01Z entry below).
*   **Reason:** Close the disclosed gap in criterion 6 so the audit trail has no outstanding items before accepting the G5 PASS outcome.
*   **Approved by:** reddybvr — PM / Engineering Lead and AML SME
*   **Related Session/Task:** S0 T0
---

## [2026-12-28T00:00:01Z] — Finding-ID numbering clarified; dry-run vs. real-audit reuse (F07)
*   **Item changed:** No document content changed; process note only, raised by the architect's review of the G5 audit report (comment 6)
*   **Description:** Finding **P1-M1-S01-F07** opened and closed by this entry. Nothing in the sprint's documents recorded that `P1-M1-S01-F01`–`F04`, as they appear in the G5 audit report's findings register (2026-12-26), are the same finding IDs and descriptions first raised in the 2026-12-18 audit dry run (`P1-M1-S01_comprehension_grid.md` R1; changelog entries above) — the real audit reused the dry-run IDs for already-closed items rather than minting new ones. Separately, the dry run also closed its own **F05** before G1 (`.DS_Store` removal from the repository; `P1-M1-S01_comprehension_grid.md` R1: "`.DS_Store` removal (F05) done"). That dry-run F05 is unrelated to, and is a different item from, the AML SME self-check finding first drafted as "F05" in this changelog and renumbered to **F06** (entry above) specifically to avoid colliding with it. Going forward: dry-run finding IDs (F01–F05, closed before G1) are never reused for a new, distinct item; any new finding raised after G1 takes the next unused number — F06, F07, and this entry's F07 continue that sequence without colliding with the dry run's F01–F05.
*   **Reason:** Keep finding IDs unambiguous between the pre-G1 audit dry run and the real G5 audit, so the audit trail does not read as though two different problems share one ID.
*   **Approved by:** reddybvr — PM / Engineering Lead
*   **Related Session/Task:** S0 T0
---

## [2026-12-28T00:00:02Z] — Session 1 executed before the Session Register existed (F08)
*   **Item changed:** No document content changed; process note only, raised by the architect's review of the G5 audit report (comment 5)
*   **Description:** Finding **P1-M1-S01-F08** opened and closed by this entry. Nothing in the sprint's documents recorded that WBS 1 / Session 1 (commit `d460c77`, `P1-M1-S01 S1 T1`, 2026-12-23T09:33:56-05:00) was committed before the Active Sprint Session Execution Registry (`.claude/memory.md`) existed at all — the registry was only created two days later, in commit `3dcc055` ("add plan-wbs-item/act-wbs-item skills and registry init docs", 2026-12-25T13:33:08-05:00). The Session Register is the Stage 2 / Gate G2 artifact ("Sessions, tasks and concurrence levels approved", `07_stage_gates_and_remediation.md`); no separate, dated G2 sign-off exists apart from the registry's own creation. So Session 1 was, as actually executed, planned and retroactively registered after the fact rather than planned-then-executed in the PLAN → CONCUR → ACT order CLAUDE.md §5 describes. History is not rewritten (06_AI_SDLC §12, consistent with how the F04 commit-naming exception was handled). No guardrail, schema, PII or security impact resulted: WBS 1 was a `[SELF-APPROVE]`, Low-reasoning session (Pydantic schema and validator models only, per the registry's own Scope/Files and Review Tier columns), and its content was unchanged by the later registry creation.
*   **Reason:** Make the actual session/registry timeline match what the audit trail implies, so a reader does not assume the Session Register existed before Session 1 ran.
*   **Approved by:** reddybvr — PM / Engineering Lead
*   **Related Session/Task:** S0 T0
---

## [2026-12-28T23:50:00Z] — Corrections: finding IDs, G5 report reissue, CONCUR, G4, concurrence-level wording
*   **Item changed:** Change log only (entries 2026-12-25T00:00:01Z, 2026-12-26T00:00:00Z, 2026-12-28T00:00:00Z, 2026-12-28T00:00:01Z, 2026-12-28T00:00:02Z); no document or code changed
*   **Description:** (1) **Finding IDs.** The G5 audit report's IDs are authoritative: the AML SME self-check finding is **P1-M1-S01-F05** (the 2026-12-28T00:00:00Z entry's "F06" means G5 F05). Dry-run findings F01–F07 are referred to as "dry-run F01–F07" (not F01–F05 as the 2026-12-28T00:00:01Z entry stated). Findings raised by the PM outside the audit use a separate series: the entry labelled "F07" is **P1-M1-S01-PM01** and the entry labelled "F08" is **P1-M1-S01-PM02**. F-numbers are not reused. (2) **G5 report reissue.** The first G5 report (2026-12-26) did not raise the criterion 6 gap; after the PM queried criterion 6, the auditor issued a corrected report adding F05 (High). The first version was not retained; the corrected `P1-M1-S01_audit_report.md` is authoritative. The 2026-12-28T00:00:00Z entry's "not addressed by the G5 audit report" refers to the first version, and the gap was raised by the PM's query, not by the architect's review. The earlier self-check noted in grid U7 / spec Part 4.5 was performed by the strategic AI, not the AML SME. (3) **CONCUR wording.** The statement "No prior sprint session ran without this wording" (2026-12-25T00:00:01Z) is withdrawn; Session 1 ran before the wording was added (see PM02). (4) **G4 same-day exception.** The build-phase checklist was drafted and approved on 2026-12-26: exception to compensating control (2), 16_PM-Context §2 — not recorded as such at the time. (5) **Concurrence-level wording.** PM02's description of WBS 1 as a "`[SELF-APPROVE]`, Low-reasoning session" uses the Session Register's own Review Tier label; the defined concurrence levels in `06_AI_SDLC_Development_Build_Phase.md` §3 are Auto-approved, Standard and Elevated. `[SELF-APPROVE]` maps to **Auto-approved** (no schema, API-contract or security-boundary impact).
*   **Reason:** Keep finding IDs unambiguous and the change log consistent with the audit report and the actual order of events (06_AI_SDLC §10, §12).
*   **Approved by:** reddybvr — PM / Engineering Lead
*   **Related Session/Task:** S0 T0
---

## [2026-12-28T23:55:00Z] — Gate G2 (Plan) signed late
*   **Item changed:** `.claude/memory.md` (Active Sprint Session Execution Registry) — G2 sign-off line added; no session/task rows changed
*   **Description:** Gate G2 ("Sessions, tasks and concurrence levels approved", `07_stage_gates_and_remediation.md`) had never been evidenced with a dated approval, as raised in PM02 above. The Session Register was created in commit `3dcc055` (2026-12-25) after Session 1 had already run (commit `d460c77`, 2026-12-23) — a gap, not a sign-off. All 5 sessions in the register are now Done and their content stands unchanged. The Engineering Lead signs G2 now, late, against the register as it exists today: sessions, WBS tasks and Review Tiers (Session 1 Auto-approved per the above; Sessions 2 and 4 Standard/architect-reviewed per their CONCUR records; Sessions 3 and 5 Auto-approved) are approved as executed. This is a late sign-off, not a claim that G2 preceded Session 1 — parallel to the G1 same-day-signing exception recorded 2026-12-22.
*   **Reason:** 07_stage_gates_and_remediation.md requires every gate to pass only on recorded evidence; G2 had none until this entry, which PM02 flagged would otherwise block G6.
*   **Approved by:** reddybvr — Engineering Lead (G2 approver, `07_stage_gates_and_remediation.md`), 2026-12-28, late sign-off
*   **Related Session/Task:** S0 T0
---

## [2026-12-28T23:59:00Z] — Gate G6 (Development Quality Gate) decision: PASS
*   **Item changed:** No document content changed; this entry is the Gate G6 deliverable (`06_AI_SDLC_Development_Build_Phase.md` §1: "Quality-gate decision recorded — `08_definition_of_done.md` met")
*   **Description:** Decided against `docs/scrum_planner/08_definition_of_done.md`'s nine steps (step 9, Close, is G7's own gate and is not assessed here):
    1. **Analysis** — Met. Comprehension grid v1.2 signed (G0, 2026-12-20/22); `P1-M1-S01_spec.md` v1.0 and `P1-M1-S01_spec_audit.md` v1.0 approved (G1, 2026-12-22); golden data received from the AML SME 2026-12-17.
    2. **Plan review** — Met, with a disclosed exception. Sessions 2 and 4 had CONCUR from the Engineering Lead before ACT; Sessions 1, 3 and 5 were Auto-approved, no CONCUR required. The Session Register itself (the plan review artifact) was created 2026-12-25, after Session 1 had already run 2026-12-23, and G2 was not signed until 2026-12-28 (PM02; late sign-off entry above) — disclosed, not hidden, and judged not to block G6 because Session 1 was Auto-approved scope (Pydantic schema only) with no schema/PII/security impact.
    3. **Development** — Met. Each session built only its registry-listed Scope/Files; no scope creep noted across WBS 1–5.
    4. **Verification** — Met. `ruff check`/`format` clean and `pytest` passing at every WBS step; 35/35 passing at completion.
    5. **Testing** — Met, with a disclosed exception. Validator run PASS (`P1-M1-S01_validator_run.md`); build-phase checklist complete and approved (G4, 2026-12-26) — drafted and approved the same day, an undocumented exception to compensating control (2) at the time, now logged (PM-Context 2026-12-28 row).
    6. **Independent review** — Met. G5 outcome PASS WITH CONDITIONS (98/100, `P1-M1-S01_audit_report.md`); its one condition, F05, is resolved (`P1-M1-S01_label_selfcheck.md`, 0 discrepancies) and the audit report's human-approver row is now signed (reddybvr, 2026-12-28).
    7. **Evidence and documentation** — Met. `evidence/` holds every WBS, PII, PR, checklist, validator-run and self-check record; `P1-M1-S01_changelog.md` is current through this entry (v1.8).
    8. **Acceptance** — Met. This entry is the quality-gate decision. MVP-build §4's M1 exit checks are both satisfied by this sprint's own completion: "tests exist before coding" (comprehension grid U12 — fully met now that the harness sprint closes) and "coding agent can read but not change golden data" (U13 — `evaluation/golden/**` deny-listed in `CLAUDE.md` §4, confirmed as the interim control).
    **Decision: G6 PASS.** Two items (2 and 5) carry disclosed, logged exceptions rather than clean passes; neither involved schema, PII, security or guardrail impact, so they do not block the gate. Step 9 (Close — retrospective, lessons, changelog reconciliation) is G7's own gate and follows next.
*   **Reason:** `07_stage_gates_and_remediation.md` requires G6 to be decided by a named human approver against recorded evidence before the sprint can proceed to G7.
*   **Approved by:** reddybvr — Named human approver (G6, `07_stage_gates_and_remediation.md`), 2026-12-28
*   **Related Session/Task:** S0 T0
---

## [2026-12-28T23:59:30Z] — Parked reference corrections; audit report moved to the sprint folder
*   **Item changed:** `P1-M1-S01_audit_payload.md` v0.5 → v0.6; `P1-M1-S01_comprehension_grid.md` v1.2 → v1.3; `P1-M1-S01_audit_report.md` moved from `docs/auditor/` to `docs/sprints/active/P1-M1-S01/`
*   **Description:** Three items from the latest review, all parked since 2026-12-22. (1) The audit payload template still cited "`P1-M1-S01_spec.md` v0.7, `P1-M1-S01_spec_audit.md` v0.6" in its header, §3 and §5, even though both were approved to v1.0 at G1 on 2026-12-22; all three updated to v1.0. (2) The comprehension grid's R3 and R4 rows said "Yes (draft)"; v1.2 (2026-12-22) had already updated the versions they cite to the G1-approved spec v1.0 / audit spec v1.0 but left the stale "(draft)" status text — corrected to "Yes". (3) `P1-M1-S01_audit_report.md` lived in `docs/auditor/`, which `repo-structure-proposal.md`'s tree and `06_AI_SDLC_Development_Build_Phase.md` §1 use for templates only (`11_sprint_spec_audit_template.md`, `13_sprint_audit_report_template.md`); every other per-sprint instance (spec, spec audit, comprehension grid, changelog, evidence) already lives under `docs/sprints/active/P1-M1-S01/`. Moved the report there to match; the PM-Context 2026-12-28 row's path reference updated accordingly. **Not in scope of this entry** (noted, not fixed): `docs/auditor/` also still holds separately-created copies of `P1-M1-S01_spec.md`, `P1-M1-S01_spec_audit.md` and `P1-M1-S01_audit_payload.md` alongside the templates — the same placement question applies to them but wasn't raised in this review.
*   **Reason:** Clear the three items parked 2026-12-22 and keep per-sprint artifacts in one consistent location, as the repo structure proposal intends.
*   **Approved by:** reddybvr — PM / Engineering Lead
*   **Related Session/Task:** S0 T0
---

## [2026-12-29T00:05:00Z] — Correction to G6 decision entry
*   **Item changed:** Change log only (entry 2026-12-28T23:59:00Z); no document or code changed
*   **Description:** (1) **M1 exit checks.** Step 8 overstated them. P1-M1-S01 is not the harness sprint (spec Part 1, out of scope: "Evaluation harness runner and reports (later M1 sprint)"). U12 ("tests exist before coding") is **partly met** — golden data v1 and its validator exist; the harness runner does not yet. U13 ("coding agent can read but not change golden data") is met by the **interim control** only (grid R2); automated proof is a later M1 sprint. M1 is not closed; the G6 PASS covers this sprint only. (2) **G6 same-day exception.** G6 was decided on 2026-12-28, the same day as the F05 self-check, the G5 human-approver sign-off and the late G2 sign-off: exception to compensating control (2), 16_PM-Context §2. (3) **Exception count.** The sprint's disclosed gate-timing exceptions are G1 (same day, 2026-12-22), G2 (late, 2026-12-28), G4 (same day, 2026-12-26) and G6 (same day, 2026-12-28); none involved schema, PII, security or guardrail impact. The G6 PASS decision stands.
*   **Reason:** Keep the G6 evidence accurate about milestone scope and gate timing (06_AI_SDLC §12).
*   **Approved by:** reddybvr — PM / Engineering Lead
*   **Related Session/Task:** S0 T0
---

## [2026-12-31T00:00:00Z] — Gate G7 (Sprint Retrospective) passed
*   **Item changed:** `P1-M1-S01_retrospective.md` v0.3 → v1.0 (approved); `15_lessons_learned_register.md` v1.3 → v1.4 (lessons P1-M1-S01-L1 to L5 added); `16_PM-Context.md` v2.1 → v2.2 (compensating control (2) replaced by a per-gate review note)
*   **Description:** Gate G7 (`06_AI_SDLC_Development_Build_Phase.md` §1: "Retrospective held, lessons logged") passed. The retrospective (Part 1) answered six questions on specification quality, agent performance, human gates, evaluation coverage, audit findings and rework, each with cited evidence. Part 2 produced five lessons (L1–L5), logged in the register the same day. The most significant lesson, L1, led to a standing-control change: compensating control (2) ("each gate is signed on a different day from the work it approves") is replaced by a one-line review note per gate sign-off, recorded in `16_PM-Context.md` §2 (2026-12-31 row) — the different-day rule had been broken at G1, G2, G4 and G6 in this sprint, none with schema, PII, security or guardrail impact. Part 3 sign-off: retrospective held; lessons logged; change log reconciled (no open items); PM (G7 approver) reddybvr, 2026-12-31; review note: "Part 1 answers checked against the cited changelog v1.10 entries; L1–L5 match register v1.4; changelog has no open items. No gaps."
*   **Reason:** `07_stage_gates_and_remediation.md` requires G7 to be evidenced by a held retrospective with lessons logged and the change log reconciled before the sprint closes.
*   **Approved by:** reddybvr — PM (G7 approver, `07_stage_gates_and_remediation.md`), 2026-12-31
*   **Related Session/Task:** S0 T0
---

## [2026-12-31T00:00:01Z] — Gate G8 (Handshake) passed; sprint closed
*   **Item changed:** `P1-M1-S01_handshake.md` v1.0 (new, signed) → v1.1 (Parts 1–2 corrected, see below); `16_PM-Context.md` v2.2 → v2.3 (G6/G7/G8 row); `docs/pm/G1_Vision_Decoupling_Retrospective.md` renamed `docs/pm/P1_milestone_retrospective.md`, v0.4 → v0.5 (M1 status row)
*   **Description:** Gate G8 (`07_stage_gates_and_remediation.md`) passed. All five WBS items in the Session Register are Done; nothing is deferred. AC 4's boundary-value clause is a manual check by design (`evidence/P1-M1-S01_wbs4_golden_v1_verification.md`), evidenced by the label self-check rows G-010, G-015 and G-016 (`evidence/P1-M1-S01_label_selfcheck.md`, 0 discrepancies). Items out of scope by design (spec Part 1) are listed in the handshake with their receiving milestone. No deferral-related lesson was raised. Review note: "WBS 1–5 checked against the Session Register and evidence/wbs1–5 records; AC 4 boundary clause confirmed manual by design (wbs4 record, label self-check G-010/G-015/G-016); out-of-scope items match spec Part 1. No gaps." **Correction:** the handshake signed as v1.0 (commit `8334b6c`) contained an earlier draft's Part 1 WBS 4 row and Part 2, which showed the AC 4 boundary clause as deferred — contradicting its own Part 3 and review note. v1.1 replaces those parts with the reviewed text; the sign-off stands. After this entry the sprint folder moves unchanged to `docs/sprints/closed/P1-M1-S01/`.
*   **Reason:** `07_stage_gates_and_remediation.md` requires every item to be confirmed done or handed off before the sprint closes and the next sprint's G0 starts.
*   **Approved by:** reddybvr — Sprint team (G8), 2026-12-31
*   **Related Session/Task:** S0 T0
---
