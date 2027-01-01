# P1-M1-S01 — Sprint Comprehension Grid

**Project:** Typology AI Core
**Template:** 10_comprehension_grid.md (v1.0)
**Version:** 1.3
**Last updated:** 2026-12-28
**Status:** Signed — G0 passed 2026-12-20 (v1.0). v1.1 corrects references after G0; the readiness outcome is unchanged (`P1-M1-S01_changelog.md`, 2026-12-22)

**Changes in v1.3 (2026-12-28):** R3 and R4's "Yes (draft)" corrected to "Yes" — v1.2 updated the cited versions to the G1-approved spec v1.0 / audit spec v1.0 but left the stale "(draft)" status text in place.

**Changes in v1.2 (2026-12-22):** R3, R4 and U8 updated to the G1-approved versions (spec v1.0, audit spec v1.0); v1.1 review row signed.

**Changes in v1.1 (2026-12-22):** R1 branch flow and file move recorded; R3, R4, R6 and U8 versions updated; R8 branch-protection date corrected to 2026-12-18; U5 label-column list and G6 row aligned with spec Part 4.2 (one file, split at load); U11 aligned with the ADR-001 v0.3 approval (single-person sign-off).

---

## Header

| Field | Entry |
| :--- | :--- |
| Sprint ID | P1-M1-S01 |
| Milestone (MVP-build §4) | M1 — Evaluation Harness First |
| MVP build steps in scope (MVP-build §3) | None directly — golden data v1 for M1 |
| Sprint specification | `P1-M1-S01_spec.md` |
| Sprint audit specification | `P1-M1-S01_spec_audit.md` |
| Concurrence for this milestone (MVP-build §4) | Standard |
| Prepared by / date | Strategic AI (Claude), Stage 1 — 2026-12-17 |

---

## Part 1 — Readiness checks

| # | Check | Source | Yes / No | Evidence / reference |
| :--- | :--- | :--- | :--- | :--- |
| R1 | Golden alerts for this feature received from the AML SME: input, expected disposition, expected reason, rule tested | MVP §4 (M1), §7; PID §5 | Yes | `golden_v1.csv` (20 alerts) drafted in Stage 1 by the strategic AI; all labels approved by the AML SME 2026-12-17; committed by the AML SME and merged to `develop` via PR #3 (2026-12-19), then separately merged to `master` via PR #4 (`feature-repo-structure` → `master`, merge commit `db8c8f6a81b50bef55093cc9896e8eadbdc584bc`, 2026-12-22) (`P1-M1-S01/evidence/P1-M1-S01_golden_v1_pr.md`). Moved to `evaluation/golden/v1/golden_v1.csv` on 2026-12-21 (commit `6d1550f`; audit dry-run finding F01 closed). `.DS_Store` removal (F05) done. `golden_candidates.csv` is not golden data and is out of `evaluation/golden/`. |
| R2 | The coding agent can read but not change the golden data | MVP §4 (M1) | Yes — interim control accepted | Full automated proof is a later M1 sprint. For P1-M1-S01: golden files authored by the AML SME and merged only through a pull request (branch protection on `master`: PR required, 0 approvals, 2026-12-18); protected paths in `.claude/settings.json` (repo-structure-proposal §4 #7). Accepted by AML SME 2026-12-17 (U2). |
| R3 | Sprint specification written, with functional and non-functional acceptance criteria | 06_AI_SDLC §2 | Yes | `P1-M1-S01_spec.md` v1.0 (approved at G1, 2026-12-22) |
| R4 | Sprint audit specification written before the coding agent sees the implementation | 06_AI_SDLC §2 | Yes | `P1-M1-S01_spec_audit.md` v1.0 (approved at G1, 2026-12-22) |
| R5 | Evaluation harness (golden dataset, test fixtures) drafted or co-reviewed with the specifications, not after coding | 06_AI_SDLC §2 | Yes | Golden format, coverage plan and invalid-case fixtures defined in spec Part 4 |
| R6 | Lessons Learned Register reviewed; lessons applied are listed in Part 2 | 15_lessons_learned_register | Yes | v1.3 reviewed; M0-L1 to M0-L3 applied (rows L-1 to L-3 below) |
| R7 | Previous sprint's retrospective held | 06_AI_SDLC §8 | N/A — with reason | First sprint of Phase 1. The M0 milestone retrospective was held (G1 Vision Decoupling Retrospective §M0, 2026-11-26). |
| R8 | Inputs this milestone depends on are available | MVP §7 | Yes | Repository merged to `master` 2026-12-08 (repo-structure-proposal v0.3); branch protection on `master` set 2026-12-18 (PR required, 0 approvals); thresholds approved as ruleset v0.1 (spec Part 4.4). Playbooks, API gateway, watchlists and LLM are not needed for this sprint. |

---

## Part 2 — Understanding check

| ID | Item | Source | Our understanding | Open question | Answer / decision | Confirmed by | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| U1 | Golden data received before coding (R1) | MVP §4 M1; 08_definition_of_done step 1 | Golden data v1 exists before the sprint, authored by the AML SME | — | R1 = Yes (AML SME, 2026-12-17) | | Confirmed |
| U2 | Coding agent cannot change golden data (R2) | MVP §4 M1 | Interim control in P1-M1-S01 (authoring by AML SME, PR approval); automated proof in a later M1 sprint | — | Interim control accepted (AML SME, 2026-12-17) | | Confirmed |
| U3 | Golden data v1 = 20 alerts | MVP §4 M1 ("growing over time") | 20 now; grows in later sprints toward 50–100 + 20–30 edge cases | — | Agreed 2026-12-06 | | Confirmed |
| U4 | Provisional ruleset v0.1 | MVP §3 Step 5; Playbook §5; HLD §1c | Values in spec Part 4.4; every label tagged v0.1 | — | Approved by AML SME 2026-12-17 | | Confirmed |
| U5 | CSV format: one golden file with inputs and labels | Guardrail #6 (Charter §8.6) | One file in `evaluation/golden/v1/`; label columns as listed in spec Part 4.2 (`expected_disposition`, `expected_reason`, `expected_flags`, `rule_tested`, `notes`, `ruleset_version`, `dataset_version`, `label_status`); the loader passes only an allowlist of input columns onward, proven by a unit test | — | One file, split at load (AML SME, 2026-12-17) | | Confirmed |
| U6 | Scenario-level inputs | ADR-001 §3 (fakes behind ports) | Inputs state what each stage observes, so labels can be tested before agents exist | — | Accepted; implemented in `golden_v1.csv` (AML SME, 2026-12-17) | | Confirmed |
| U7 | Coverage plan G-001 to G-020 | Spec Part 4.5 | Every rule ≥ 2 alerts; every fail-safe path; all boundaries | — | `golden_v1.csv` approved by AML SME 2026-12-17; Stage 1 self-check 0 mismatches | | Confirmed |
| U8 | Spec acceptance criteria 1–11 | Spec v1.0 Part 2 | Verified inside the sprint; evidence in `docs/sprints/active/P1-M1-S01/evidence/` | — | Understood; confirmed by the Part 3 signatures | | Confirmed |
| U9 | Does `POSSIBLE_INJECTION` block an FP recommendation (G-020)? | MVP §3 Step 5 ("no flags"); HLD §1a, §1d | Interpretation for ruleset v0.1: in rule 6, "no flags" means no red flags and no `SYSTEM_ERROR` / `NO_PLAYBOOK` flag; `POSSIBLE_INJECTION` is shown to the analyst but does not change the disposition (HLD §1d: the model cannot change routing) | Literal MVP wording says "no flags"; interpretation to be recorded in PM-Context and re-assessed before auto-close (Phase 2) | B: fp, rule 6, flag recorded (AML SME, 2026-12-17) | | Confirmed |
| U10 | Table-creation order not in this sprint | 16_PM-Context change log 2026-12-13 | Belongs to the first M2 sprint | — | Decided 2026-12-13 | | Confirmed |
| U11 | ADR-001 approval | ADR-001 status, §6 | Approved by the Engineering Lead before G1 closes (single-person sign-off, accepted risk, 16_PM-Context §2; no independent co-signer); compensating control: G5 auditor checks ADR-001 compliance (spec audit dimension 02) | — | ADR-001 v0.3 approved 2026-12-21 (ADR-001 §6) | | Confirmed |
| U12 | Exit check: tests exist before coding | MVP §4 M1 | Partly met by this sprint (golden data); fully met when the harness sprint closes | — | | | Confirmed |
| U13 | Exit check: agent can read but not change golden data | MVP §4 M1 | See U2 | — | Interim control accepted (U2) | | Confirmed |
| L-1 | Lesson M0-L1: named second approver | 15_lessons_learned_register | Not applied in the Phase 1 build: one person holds all sign-off roles (single-person sign-off, accepted risk (16_PM-Context §2)). Compensating controls: G5 AI auditor re-derives every label; each gate signed on a different day from the work; independent human review restored before validation on real alerts | — | Accepted risk (2026-12-18) | | Confirmed |
| L-2 | Lesson M0-L2: cited sources must exist | 15_lessons_learned_register | Every citation in P1-M1-S01 documents points to a KB document and section; checked at G1 | — | | | Confirmed |
| L-3 | Lesson M0-L3: status and approver kept separate | 15_lessons_learned_register | M1 status tracked only in the G1 Vision Decoupling Retrospective milestone table | — | | | Confirmed |

### Guardrail rows

| ID | Item | Source | Our understanding | Status |
| :--- | :--- | :--- | :--- | :--- |
| G1 | The AI never makes the final call | Charter §8.1 | N/A — no pipeline. Labels are expected recommendations, set by the AML SME | Confirmed |
| G2 | Any red flag forces escalation | Charter §8.2 | Applies to label content: G-001 to G-004 labelled escalate with low scores | Confirmed |
| G3 | Failures never become False Positives | Charter §8.3 | Applies to label content: G-005 to G-008 labelled medium with low scores | Confirmed |
| G4 | No raw PII outside the Secure Enclave | Charter §8.4 | Applies: golden data synthetic only; manual PII review (spec criterion 8) | Confirmed |
| G5 | Read-only on source systems | Charter §8.5 | N/A — no source-system access | Confirmed |
| G6 | No ground-truth leakage | Charter §8.6 | Applies: label columns sit in `golden_v1.csv` but are split off at load — the loader passes only the allowlisted input columns (spec Part 4.1, criterion 5) | Confirmed |
| G7 | The LLM never supplies facts | Charter §8.7 | N/A — no LLM use | Confirmed |
| G8 | Out of scope for Phase 1 — not built | MVP §5 | Nothing out of scope is built | Confirmed |

---

## Part 3 — Sign-off

| Role | Name | Date | Confirms |
| :--- | :--- | :--- | :--- |
| Engineering Lead / Architect and AML SME (one person; single-person sign-off, accepted risk (16_PM-Context §2)) | reddybvr | 2026-12-20 | Readiness checks complete; technical, golden-data, business-rule and routing items understood |
| Same role — v1.1 corrections reviewed (no change to readiness outcome) | reddybvr | 2026-12-22 | v1.1 changes listed in the header and in `P1-M1-S01_changelog.md` are reference corrections only |

Stage 2 planning begins once all readiness checks are Yes (or N/A with an accepted reason) and no row in Part 2 is Open.
