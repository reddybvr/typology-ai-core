# P1-M1-S01 — Sprint Audit Specification

**Project:** Typology AI Core
**Template:** 11_sprint_spec_audit_template.md (v1.0)
**Version:** 1.0
**Last updated:** 2026-12-22
**Status:** Approved — G1 passed 2026-12-22

Fixed before the coding agent sees the implementation, so the criteria cannot move after the solution exists (06_AI_SDLC §2). Any change after G1 approval is recorded in `P1-M1-S01_changelog.md`.

**Changes in v1.0 (2026-12-22):** approved at G1; no content change from v0.6. Criteria are now fixed; any change is recorded in `P1-M1-S01_changelog.md`. Signed on the same day as the v0.7 / v0.6 reference corrections: exception to compensating control (2), recorded in `P1-M1-S01_changelog.md` (2026-12-22) and 16_PM-Context v2.0.

**Changes in v0.6 (2026-12-22):** dimension 05 wording aligned with the ADR-001 v0.3 approval (single-person sign-off, no independent co-signer; 2026-12-21); Part 4 reference updated to repo-structure-proposal v0.6.

---

## Header

| Field | Entry |
| :--- | :--- |
| Sprint ID | P1-M1-S01 |
| Milestone (MVP-build §4) | M1 — Evaluation Harness First |
| Sprint specification | `P1-M1-S01_spec.md` |
| Comprehension grid | `P1-M1-S01_comprehension_grid.md` |
| Independent auditor (Stage 5) | Gemini (a model separate from the builder), plus the PM / Engineering Lead as human approver (06_AI_SDLC §1, §6; single-person sign-off, accepted risk (16_PM-Context §2)) |
| Prepared by / date | Strategic AI (Claude), Stage 1 — 2026-12-17 |

---

## Part 1 — Audit criteria by dimension

Weights as in the template (total 100).

| # | Dimension | Weight | What the auditor will check for this sprint | Evidence required |
| :--- | :--- | :--- | :--- | :--- |
| 01 | Functional Correctness | 15 | Spec criteria 1–4, 7 and 11 met: file, columns, 20 rows, valid values, coverage per Part 4.5, only approved labels accepted | Validator output; coverage report |
| 02 | Architecture Compliance | 15 | Validator uses Pydantic v2, `strict=True`, `extra="forbid"` (ADR-001 §2); code sits under `evaluation/`, not `src/`; golden file only at `evaluation/golden/v1/golden_v1.csv`; `golden_candidates.csv` not under `evaluation/golden/` (repo-structure-proposal §3, §4 #4) | Git diff scoped to sprint commits |
| 03 | Security | 15 | No secrets or credentials in committed files; golden file merged only through a pull request (PR required, 0 approvals) | Git diff; pull-request record |
| 04 | Data Privacy / PII | 10 | The golden file is synthetic; no real names, identifiers, account numbers or contact details (spec criterion 8) | Manual PII review record signed by the AML SME |
| 05 | AI / Model Governance | 5 | Golden labels drafted in Stage 1 and approved by the AML SME, committed by the AML SME, never by the coding agent (06_AI_SDLC §2; spec criterion 9); ADR-001 approved (single-person sign-off, accepted risk, 16_PM-Context §2 — no independent co-signer) | Git history; ADR-001 §6 |
| 06 | Responsible AI / Guardrails | 10 | Labels encode guardrails #2 and #3: every red-flag case labelled escalate; every failure case labelled medium, never fp. No ground-truth leakage (guardrail #6): the loader passes only allowlisted input columns; unit test proves no label column reaches its output (spec criterion 5) | `golden_v1.csv`; loader unit test |
| 07 | Explainability / Traceability | 5 | Every label carries `ruleset_version` and `dataset_version`; every validator run records file hashes and versions | Validator evidence records |
| 08 | AI Evaluations | 10 | **Auditor cross-check:** for each of the 20 alerts, re-derive the disposition and rule from the input columns of `golden_v1.csv` using ruleset v0.1 (spec Part 4.4, including the rule 6 interpretation) and the six-rule order; report any mismatch with the label columns as a finding. Threshold: 20 of 20 match | Auditor's own derivation table in the audit report |
| 09 | Observability | 5 | Each validator run writes timestamp, versions, file SHA-256, counts and result to `docs/sprints/active/P1-M1-S01/evidence/` (spec Part 3) | Evidence records |
| 10 | Testing | 5 | Validator and loader unit tests cover the valid file and every invalid case in spec Part 4.6; all pass | `pytest` output |
| 11 | Documentation | 5 | Spec, audit spec, grid, change log and evidence follow `P1-M1-S01_<artifact>.md` naming and sit in `docs/sprints/active/P1-M1-S01/` (evidence in its `evidence/` subfolder); every cited source exists in the KB (15_lessons_learned_register M0-L2) | File listing; citation check |

---

## Part 2 — Mandatory controls

**Mandatory minimums**

| Control area | Minimum required for this sprint |
| :--- | :--- |
| Security | Dimension 03 has no unresolved High or Critical finding |
| Privacy | Dimension 04: PII review signed by the AML SME; zero real-data findings |
| AI Safety | Dimension 06: zero red-flag cases labelled other than escalate; zero failure cases labelled fp; zero label columns in the loader's output |
| Applicable Regulatory Controls | Single-person sign-off recorded as an accepted risk (16_PM-Context §2); every golden label independently re-derived by the auditor (dimension 08, 20 of 20) |

**Project mandatory controls (07_stage_gates, from MVP §2 and §8)**

| Control | Applies to this sprint? | If N/A, reason |
| :--- | :--- | :--- |
| 100% escalation on alerts with red flags | N/A | No pipeline is built. The control is encoded in the labels (dimension 06) and is measured from M5. |
| 100% of failed or incomplete alerts routed to Medium, never False Positive | N/A | No pipeline is built. Encoded in the labels (dimension 06); measured from M3–M5. |
| Zero raw PII observable downstream of the Secure Enclave | N/A | No enclave or pipeline. Golden data is synthetic (dimension 04). |
| One complete decision record per alert, with the rule fired and every version used | N/A | No decision records are produced. |
| Same evidence and same disposition on re-run of the same alert | N/A | No pipeline run. |
| Every narrative passes the grounding checks or uses the flagged template fallback | N/A | No narrative generation (M6). |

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
| Git diff | Scoped to the approved session boundary | Scoped to P1-M1-S01 commits only |
| Test results | Structured summary with references to full logs | Structured summary + full `pytest` log |
| Evaluation results | Structured summary with references to full logs | Full validator and coverage output (small) |
| Evaluation traces | Sampled or aggregated | N/A — no pipeline traces |
| Golden data | — | **Full** `golden_v1.csv` (needed for the dimension 08 cross-check) |
| Completed build-phase checklist (09) | Full | Full; items not applicable marked N/A with reason |
| Architecture standards; security / governance controls | References | References: ADR-001 v0.3, repo-structure-proposal v0.6, 07_stage_gates |

---

## Part 5 — Approval (Gate G1, 07_stage_gates)

| Role | Name | Date |
| :--- | :--- | :--- |
| Engineering Lead and AML SME (one person; single-person sign-off, accepted risk (16_PM-Context §2)) | reddybvr | 2026-12-22 |
