# Sprint Audit Specification — Template

**Project:** Typology AI Core
**Artifact name per sprint:** `sprint_<ID>_spec_audit.md` (AI SDLC §2)
**Used:** Stage 1 — Development Specification, before coding. Approved at Gate G1 (AI SDLC §16).
**Template version:** 1.0
**Last updated:** 2026-11-07

The audit specification is established before the coding agent sees the implementation, so the acceptance criteria are not moved after the solution has been produced (AI SDLC §2). Any change after approval is recorded in the sprint change log (AI SDLC §12).

---

## Header

| Field | Entry |
| :--- | :--- |
| Sprint ID | |
| Milestone (MVP-build §4) | |
| Sprint specification | `sprint_<ID>_spec.md` |
| Comprehension grid | `sprint_<ID>_comprehension_grid.md` |
| Prepared by / date | |

---

## Part 1 — Audit criteria by dimension

The eleven dimensions follow the sprint audit structure in AI SDLC §9. Weights are the illustrative weights in AI SDLC §7.

| # | Dimension (§9) | Weight (§7) | What the auditor will check for this sprint | Evidence required |
| :--- | :--- | :--- | :--- | :--- |
| 01 | Functional Correctness | 15 | | |
| 02 | Architecture Compliance | 15 | | |
| 03 | Security | 15 | | |
| 04 | Data Privacy / PII | 10 | | |
| 05 | AI / Model Governance | 5 | | |
| 06 | Responsible AI / Guardrails | 10 | | |
| 07 | Explainability / Traceability | 5 | | |
| 08 | AI Evaluations (include the evaluation thresholds for this sprint) | 10 | | |
| 09 | Observability | 5 | | |
| 10 | Testing | 5 | | |
| 11 | Documentation | 5 | | |


---

## Part 2 — Mandatory controls

A high aggregate score does not compensate for a failure here (AI SDLC §7, §16).

**Mandatory minimums (AI SDLC §7)**

| Control area | Minimum required for this sprint |
| :--- | :--- |
| Security | |
| Privacy | |
| AI Safety | |
| Applicable Regulatory Controls | |

**Project mandatory controls (AI SDLC §16, from MVP-build §2 and §8)**

| Control | Applies to this sprint? (Yes / N/A) | If N/A, reason |
| :--- | :--- | :--- |
| 100% escalation on alerts with red flags | | |
| 100% of failed or incomplete alerts routed to Medium, never False Positive | | |
| Zero raw PII observable downstream of the Secure Enclave | | |
| One complete decision record per alert, with the rule fired and every version used | | |
| Same evidence and same disposition on re-run of the same alert | | |
| Every narrative passes the grounding checks or uses the flagged template fallback | | |

---

## Part 3 — Pass rule and outcomes (AI SDLC §7)

- Overall score ≥ 85
- AND mandatory minimums for Security, Privacy, AI Safety and applicable Regulatory Controls met
- AND zero unresolved Critical findings

Possible outcomes: **PASS | PASS WITH CONDITIONS | FAIL**

---

## Part 4 — Auditor input preparation (AI SDLC §7)

The summarization level per artifact type is defined here, up front, so the auditor's evidence base is consistent sprint to sprint.

| Input | Default rule (§7) | Level for this sprint |
| :--- | :--- | :--- |
| Sprint Specification | Full | |
| Sprint Audit Specification | Full | |
| Git diff | Scoped to the approved session boundary, not the full repository history | |
| Test results | Structured summary (pass/fail counts, failure detail, threshold deltas) with references to full logs | |
| Evaluation results | Structured summary with references to full logs | |
| Evaluation traces | Sampled or aggregated (representative traces plus aggregate metrics) | |
| Completed Section 15 checklist | Full | |
| Architecture standards; security / governance controls | References | |

---

## Part 5 — Approval (Gate G1, AI SDLC §16)

| Role | Name | Date |
| :--- | :--- | :--- |
| Engineering Lead | | |
| AML SME | | |
