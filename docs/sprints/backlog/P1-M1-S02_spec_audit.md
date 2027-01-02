# P1-M1-S02 — Sprint Audit Specification

**Project:** Typology AI Core
**Template:** 11_sprint_spec_audit_template.md (v1.0)
**Version:** 0.1
**Last updated:** 2027-01-01
**Status:** Draft — G1 not signed

Fixed before the coding agent sees the implementation, so the criteria cannot move after the solution exists (06_AI_SDLC §2). Any change after G1 approval is recorded in `P1-M1-S02_changelog.md`.

---

## Header

| Field | Entry |
| :--- | :--- |
| Sprint ID | P1-M1-S02 |
| Milestone (MVP-build §4) | M1 — Evaluation Harness First |
| Sprint specification | `P1-M1-S02_spec.md` |
| Comprehension grid | `P1-M1-S02_comprehension_grid.md` |
| Independent auditor (Stage 5) | Gemini (a model separate from the builder), plus the PM / Engineering Lead as human approver (06_AI_SDLC §1, §6; single-person sign-off, accepted risk (16_PM-Context §2)) |
| Audit payload | `M1_audit_payload_template.md` v0.6 |
| Prepared by / date | Strategic AI (Claude), Stage 1 — 2027-01-01 |

---

## Part 1 — Audit criteria by dimension

Weights as in the template (total 100).

| # | Dimension | Weight | What the auditor will check for this sprint | Evidence required |
| :--- | :--- | :--- | :--- | :--- |
| 01 | Functional Correctness | 15 | Spec criteria 1–3, 5, 10 and 11 met: manifest complete and correct; manifest test covers cases M-1 to M-5 (spec Part 4.2); label-column check covers the rule in Part 4.1; deny-list test checks every required entry | Manifest file; `pytest` output; test source in the diff |
| 02 | Architecture Compliance | 15 | New import-linter contract as in criterion 4; all five contracts pass; no existing contract removed or weakened, or any change is in the change log with a CONCUR record; new tests under `tests/`, no production code under `src/` changed | `lint-imports` output; git diff; change log |
| 03 | Security | 15 | CI runs on push and PR and passes on the final commit (criterion 6); branch protection requires PR and the CI check (criterion 7); no secrets in committed files; residual shell-write risk recorded as in spec Part 3 | CI run record; branch-protection output; git diff |
| 04 | Data Privacy / PII | 10 | No data file added in the sprint; the two unreviewed labelled files removed (criterion 9) | Git diff; git history |
| 05 | AI / Model Governance | 5 | Manifest and file removals committed by the AML SME, not the coding agent; no change under `evaluation/golden/**` by the agent; golden content unchanged (criterion 10) | Git history; PR record |
| 06 | Responsible AI / Guardrails | 10 | **Guardrail #6:** labels only in protected paths (criterion 3); decision code cannot import `evaluation` (criterion 4); agent cannot edit golden data or push (criterion 5) | Test and `lint-imports` output |
| 07 | Explainability / Traceability | 5 | Every session commit follows `P1-M1-S02 S<n> T<n>:`; every WBS evidence record names its commit; CODEOWNERS and CI changes traceable to a session | Git log; evidence records |
| 08 | AI Evaluations | 10 | Golden data v1 SHA-256 unchanged (`68550b72…`); manifest test passes on the real folder and fails on each changed copy (M-2 to M-5). No label re-derivation this sprint (labels unchanged) | `pytest` output; manifest |
| 09 | Observability | 5 | Evidence records give commit, counts and results; CI record gives run URL and per-step result (spec Part 3) | Evidence records |
| 10 | Testing | 5 | New tests are not vacuous (payload hard constraint 4): each fails on the case it guards; all existing tests still pass | Test source; `pytest` output |
| 11 | Documentation | 5 | Sprint files follow `P1-M1-S02_<artifact>.md` in `docs/sprints/active/P1-M1-S02/`; every cited source exists (M0-L2); every gate sign-off has a review note (16_PM-Context §2); finding IDs use the three series (P1-M1-S01-L4) | File listing; sign-off tables; change log |

---

## Part 2 — Mandatory controls

**Mandatory minimums**

| Control area | Minimum required for this sprint |
| :--- | :--- |
| Security | Dimension 03 has no unresolved High or Critical finding; CI check required on `master` |
| Privacy | Dimension 04: no data file added; unreviewed labelled files removed |
| AI Safety | Dimension 06: zero label columns outside protected paths; zero imports of `evaluation` from decision code; deny-list test passes |
| Applicable Regulatory Controls | Single-person sign-off recorded as an accepted risk (16_PM-Context §2), including code-owner review off (grid D2); golden data written only by the AML SME |

**Project mandatory controls (07_stage_gates, from MVP §2 and §8)**

| Control | Applies to this sprint? | If N/A, reason |
| :--- | :--- | :--- |
| 100% escalation on alerts with red flags | N/A | No pipeline; labels unchanged since P1-M1-S01 |
| 100% of failed or incomplete alerts routed to Medium, never False Positive | N/A | No pipeline; labels unchanged |
| Zero raw PII observable downstream of the Secure Enclave | N/A | No enclave or pipeline; no data file added |
| One complete decision record per alert, with the rule fired and every version used | N/A | No decision records |
| Same evidence and same disposition on re-run of the same alert | N/A | No pipeline run |
| Every narrative passes the grounding checks or uses the flagged template fallback | N/A | No narrative generation (M6) |

---

## Part 3 — Pass rule and outcomes

- Overall score ≥ 85
- AND mandatory minimums in Part 2 met
- AND zero unresolved Critical findings

Possible outcomes: **PASS | PASS WITH CONDITIONS | FAIL**

---

## Part 4 — Auditor input preparation

| Input | Default rule | Level for this sprint |
| :--- | :--- | :--- |
| Sprint Specification | Full | Full |
| Sprint Audit Specification | Full | Full |
| Git diff | Scoped to the approved session boundary | Scoped to `P1-M1-S02` commits (`--grep="^P1-M1-S02 S"`), including `S0 T0` |
| Test results | Structured summary with references to full logs | Full `pytest` and `lint-imports` output (small) |
| Evaluation results | Structured summary with references to full logs | Manifest test result |
| Evaluation traces | Sampled or aggregated | N/A — no pipeline traces |
| Golden data | — | `MANIFEST.sha256` in full; `golden_v1.csv` not needed (no label cross-check; payload block 3.3 "Not applicable") |
| Self-check record (payload 2.9) | — | Not applicable — the spec names no self-check |
| Completed build-phase checklist (09) | Full | Full; items not applicable marked N/A with reason |
| Sprint-specific evidence (payload 2.13) | — | CI run record; branch-protection output; `.github/CODEOWNERS`; `.claude/settings.json` |
| Architecture standards; security / governance controls | References | References: ADR-001 v0.3, repo-structure-proposal v0.6, 07_stage_gates, 16_PM-Context §2 |

---

## Part 5 — Approval (Gate G1, 07_stage_gates)

| Role | Name | Date |
| :--- | :--- | :--- |
| Engineering Lead and AML SME (one person; single-person sign-off, accepted risk (16_PM-Context §2)) | | |
| Review note (16_PM-Context §2, control (2)) | [What was checked and what was found] | |
