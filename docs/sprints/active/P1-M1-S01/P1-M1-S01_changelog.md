# P1-M1-S01 — Sprint Change Log

**Template:** 12_sprint_changelog_template.md (v2.0)
**Version:** 1.4
**Last updated:** 2026-12-26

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
