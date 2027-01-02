# P1-M1-S02 — Sprint Comprehension Grid

**Project:** Typology AI Core
**Template:** 10_comprehension_grid.md (v1.0)
**Version:** 0.1
**Last updated:** 2027-01-01
**Status:** Draft — G0 not signed

---

## Header

| Field | Entry |
| :--- | :--- |
| Sprint ID | P1-M1-S02 |
| Milestone (MVP-build §4) | M1 — Evaluation Harness First |
| MVP build steps in scope (MVP-build §3) | None directly — golden-data protection for M1 |
| Sprint specification | `P1-M1-S02_spec.md` |
| Sprint audit specification | `P1-M1-S02_spec_audit.md` |
| Concurrence for this milestone (MVP-build §4) | Standard |
| Prepared by / date | Strategic AI (Claude), Stage 1 — 2027-01-01 |

---

## Part 1 — Readiness checks

| # | Check | Source | Yes / No | Evidence / reference |
| :--- | :--- | :--- | :--- | :--- |
| R1 | Golden alerts for this feature received from the AML SME | MVP §4 (M1), §7; PID §5 | Yes — no new golden data | This sprint protects golden data v1; it adds no alerts. `evaluation/golden/v1/golden_v1.csv` unchanged, SHA-256 `68550b724570d972cf708721f6ad8b707a15cac5f1ec98fcbe493a1665ebcb02` (`P1-M1-S01/evidence/P1-M1-S01_golden_v1_pr.md`) |
| R2 | The coding agent can read but not change the golden data | MVP §4 (M1) | Yes — interim control; this sprint builds the automated proof | Interim control from P1-M1-S01 (grid R2): deny list in `.claude/settings.json` (`Edit(/evaluation/golden/**)`, `Bash(git push *)`), PR required on `master`. Automated proof is this sprint's goal (spec Part 1) |
| R3 | Sprint specification written, with functional and non-functional acceptance criteria | 06_AI_SDLC §2 | Yes (draft) | `P1-M1-S02_spec.md` v0.1 |
| R4 | Sprint audit specification written before the coding agent sees the implementation | 06_AI_SDLC §2 | Yes (draft) | `P1-M1-S02_spec_audit.md` v0.1 |
| R5 | Evaluation harness (golden dataset, test fixtures) drafted or co-reviewed with the specifications, not after coding | 06_AI_SDLC §2 | Yes | No new golden data. Test cases for the manifest and label checks are defined in spec Part 4 and use temporary copies, never the real golden folder |
| R6 | Lessons Learned Register reviewed; lessons applied are listed in Part 2 | 15_lessons_learned_register | Yes | v1.4 reviewed; M0-L1 to M0-L3 and P1-M1-S01-L1 to L5 applied (rows L-1 to L-8) |
| R7 | Previous sprint's retrospective held | 06_AI_SDLC §11 | Yes | `P1-M1-S01_retrospective.md` v1.0 (G7, 2026-12-31); handshake v1.1 (G8, 2026-12-31): nothing deferred |
| R8 | Inputs this milestone depends on are available | MVP §7 | Yes, if D3 is confirmed | GitHub Actions and branch protection work on the public repository (GitHub Free); `master` merged to `e0a53a0` (PR #6, 2027-01-01) with the templates that carry lessons L2–L5 |

---

## Part 2 — Understanding check

| ID | Item | Source | Our understanding | Open question | Answer / decision | Confirmed by | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| U1 | Sprint goal: automated proof that the coding agent can read but not change golden data | MVP §4 M1 exit check; P1-M1-S01 spec Part 1 (out of scope) | Four controls, each proven by a test or CI record: golden manifest, CI check, leakage import contract, agent deny-list test; plus branch protection requiring CI | — | | | Open |
| U2 | `MANIFEST.sha256` lives at `evaluation/golden/MANIFEST.sha256` | repo-structure-proposal §6 | Inside the deny-listed folder, so the coding agent cannot edit it with its file tools; created and committed by the AML SME through a PR, like the golden data | — | | | Open |
| U3 | Coding agent can still change files through the shell | `.claude/settings.json` (deny list covers `Edit`, not shell writes) | The deny list cannot stop every shell write. The control is detection plus a block: the CI manifest check fails on any change, the agent cannot push (`Bash(git push *)` denied), and branch protection blocks a merge while CI fails | Accept this as the design? | Recommended: accept; recorded as residual risk in spec Part 3 | | Open |
| U4 | No label columns outside the protected folder | Guardrail #6 (Charter §8.6) | A test fails if any tracked CSV has a label column (P1-M1-S01 spec Part 4.2) outside `evaluation/golden/` and the invalid-case fixtures `evaluation/fixtures/synthetic/invalid_*.csv` | — | | | Open |
| U5 | Leakage import contract | ADR-001; CLAUDE.md §3; repo-structure-proposal §4 #16 | New import-linter contract: nothing in `typology_core` or the two services imports `evaluation`. `lint-imports` runs in CI with all five contracts; no existing contract is removed or weakened | Some existing contracts name modules that do not exist yet (e.g. `orchestration.routing`) | Builder reports at PLAN how `lint-imports` handles them; any contract change goes to CONCUR and the change log | | Open |
| U6 | Spec acceptance criteria 1–11 | Spec v0.1 Part 2 | Verified inside the sprint; evidence in `docs/sprints/active/P1-M1-S02/evidence/` | — | | | Open |
| U7 | Exit check: tests exist before coding | MVP §4 M1 | Not this sprint — the harness runner is the next M1 sprint | — | Unchanged from P1-M1-S01 (partly met) | | Open |
| U8 | Exit check: agent can read but not change golden data | MVP §4 M1 | **Met at the end of this sprint** if criteria 1–7 pass (replaces the interim control) | — | | | Open |
| D1 | Two unreviewed labelled files, used by no code or document: `HI-Medium_accounts_synthetic_labeled_50.csv` (repo root) and `evaluation/fixtures/synthetic/HI-Medium_accounts_50_records.csv` (50 rows each; label columns such as `expected_disposition`, `rule_tested`, `label_status`; added in commit `ba0728d`, 2026-12-18) | Guardrail #6; P1-M1-S01 spec criterion 9 (candidates not golden) | Labels outside `evaluation/golden/`, not approved (`label_status` "synthetic test label - await"), not protected; both would fail criterion 3 | Remove, or keep as candidates? | **Recommended: remove both from the repository** (the AML SME commits the removal, `S0 T0`, before Session 1; history keeps them). If either is kept, it needs AML SME approval as golden data and must move under `evaluation/golden/` | | Open |
| D2 | CODEOWNERS with one person | 16_PM-Context §2 (single-person sign-off); repo-structure-proposal §4 #14 | GitHub does not let a PR author approve their own PR, so "require review from Code Owners" would block every merge | Populate and enforce? | **Recommended: populate CODEOWNERS with the real owner for every controlled path; leave code-owner review off** — recorded as part of the single-person accepted risk. CI status check is the enforced control | | Open |
| D3 | Repository visibility | GitHub Free plan | Branch protection and required status checks work only on public repos on GitHub Free | Stay public? | **Recommended: stay public for M1** (synthetic data only); revisit before any real data | | Open |
| L-1 | Lesson M0-L1: named second approver | 15_lessons_learned_register | Not applied: single-person sign-off, accepted risk (16_PM-Context §2), with compensating controls (1) Gemini audit, (2) review note per gate, (3) independent human reviewer before real alerts | — | | | Open |
| L-2 | Lesson M0-L2: cited sources must exist | 15_lessons_learned_register | Every citation in the S02 documents points to an existing document and section; checked at G1 | — | | | Open |
| L-3 | Lesson M0-L3: status and approver kept separate | 15_lessons_learned_register | M1 status kept only in `P1_milestone_retrospective.md` (formerly G1 Vision Decoupling Retrospective) | — | | | Open |
| L-4 | P1-M1-S01-L1: review note instead of a waiting day | 15_lessons_learned_register; 16_PM-Context §2 | Every gate sign-off in S02 carries a one-line review note; the Session Register plans a date for each gate | — | | | Open |
| L-5 | P1-M1-S01-L2: register approved before Session 1 | CLAUDE.md §5 | No S02 session starts until the Session Register is committed and G2 is signed | — | | | Open |
| L-6 | P1-M1-S01-L3: keep every audit report version | M1_audit_payload_template v0.6 | Each Gemini report saved as `P1-M1-S02_audit_report_v<n>.md` before any follow-up question | — | | | Open |
| L-7 | P1-M1-S01-L4: separate finding-ID series | M1_audit_payload_template v0.6; 12_sprint_changelog_template v2.1 | `P1-M1-S02-DR-Fnn` / `-Fnn` / `-PMnn`, never reused | — | | | Open |
| L-8 | P1-M1-S01-L5: payload matches the spec | M1_audit_payload_template v0.6 | Spec Part 2 names the evidence file, producer and payload block for every criterion; checked at G1. No self-check is named, so block 2.9 is "Not applicable" | — | | | Open |

### Guardrail rows

| ID | Item | Source | Our understanding | Status |
| :--- | :--- | :--- | :--- | :--- |
| G1 | The AI never makes the final call | Charter §8.1 | N/A — no pipeline | Open |
| G2 | Any red flag forces escalation | Charter §8.2 | N/A — labels unchanged; no routing code | Open |
| G3 | Failures never become False Positives | Charter §8.3 | N/A — labels unchanged; no routing code | Open |
| G4 | No raw PII outside the Secure Enclave | Charter §8.4 | Applies lightly: no data files added; D1 removes an unreviewed data file | Open |
| G5 | Read-only on source systems | Charter §8.5 | N/A — no source-system access | Open |
| G6 | No ground-truth leakage | Charter §8.6 | **Applies — core of this sprint:** labels only in protected paths (criterion 3); decision code cannot import `evaluation` (criterion 4) | Open |
| G7 | The LLM never supplies facts | Charter §8.7 | N/A — no LLM use | Open |
| G8 | Out of scope for Phase 1 — not built | MVP §5 | Nothing out of scope is built | Open |

---

## Part 3 — Sign-off

| Role | Name | Date | Confirms |
| :--- | :--- | :--- | :--- |
| Engineering Lead / Architect and AML SME (one person; single-person sign-off, accepted risk (16_PM-Context §2)) | | | Readiness checks complete; technical and golden-data items understood; D1–D3 decided |
| Review note (16_PM-Context §2, control (2)) | | | [What was checked and what was found] |

Stage 2 planning begins once all readiness checks are Yes and no row in Part 2 is Open.
