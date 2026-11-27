# Sprint Audit Report — Template

**Project:** Typology AI Core
**Artifact name per sprint:** `sprint_<ID>_audit_report.md` (AI SDLC §13)
**Used:** Stage 5 — Independent AI Audit, after Gate G4. Consumed by the Development Quality Gate (Stage 6). Gate G5 (AI SDLC §16).
**Template version:** 1.0
**Last updated:** 2026-11-07

Once issued, an audit report is not retroactively edited; corrections are recorded as new entries and cross-referenced in the sprint change log (AI SDLC §12, §13).

---

## 1. Audit metadata (AI SDLC §13)

| Field | Entry |
| :--- | :--- |
| Sprint ID | |
| Session IDs | |
| Auditor model / version | |
| Audit date | |
| Audit specification used | `sprint_<ID>_spec_audit.md` |

**Inputs reviewed (AI SDLC §7)**

| Input | Reference | Received (Yes / No) |
| :--- | :--- | :--- |
| Sprint Specification | | |
| Sprint Audit Specification | | |
| Git diff | | |
| Test results | | |
| Evaluation results | | |
| Completed Section 15 checklist | | |
| Architecture standards | | |
| Security / governance controls | | |

---

## 2. Score by dimension (AI SDLC §7, §9)

| # | Dimension | Weight (§7) | Score awarded | Notes |
| :--- | :--- | :--- | :--- | :--- |
| 01 | Functional Correctness | 15 | | |
| 02 | Architecture Compliance | 15 | | |
| 03 | Security | 15 | | |
| 04 | Data Privacy / PII | 10 | | |
| 05 | AI / Model Governance | 5 | | |
| 06 | Responsible AI / Guardrails | 10 | | |
| 07 | Explainability / Traceability | 5 | | |
| 08 | AI Evaluations | 10 | | |
| 09 | Observability | 5 | | |
| 10 | Testing | 5 | | |
| 11 | Documentation | 5 | | |
| | **Total** | **100** | | |


---

## 3. Critical-control status (AI SDLC §13, §16)

Reported pass/fail, not only as a score.

| Control | Pass / Fail / N/A | Evidence reference |
| :--- | :--- | :--- |
| Security | | |
| Privacy | | |
| AI Safety | | |
| Applicable Regulatory Controls | | |
| 100% escalation on alerts with red flags | | |
| 100% of failed or incomplete alerts routed to Medium, never False Positive | | |
| Zero raw PII observable downstream of the Secure Enclave | | |
| One complete decision record per alert, with the rule fired and every version used | | |
| Same evidence and same disposition on re-run of the same alert | | |
| Every narrative passes the grounding checks or uses the flagged template fallback | | |

---

## 4. Findings register (AI SDLC §13)

| Finding ID | Severity (Critical / High / Medium / Low) | Dimension (§7) | Description | Evidence Reference | Remediation Required | Status (Open / Remediated / Accepted Risk) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| | | | | | | |

---

## 5. Outcome (AI SDLC §7, §13)

**Pass rule:** overall score ≥ 85 AND mandatory minimums met AND zero unresolved Critical findings.

| Field | Entry |
| :--- | :--- |
| Overall score | |
| Mandatory minimums met (Yes / No) | |
| Unresolved Critical findings (count) | |
| **Outcome** | PASS / PASS WITH CONDITIONS / FAIL |

**Conditions (PASS WITH CONDITIONS only)** — each must be resolved and approved before the Development Quality Gate (AI SDLC §8, G6).

| # | Condition | Related Finding ID | Resolved (Yes / No) | Approved by |
| :--- | :--- | :--- | :--- | :--- |
| | | | | |

**If FAIL:** return to the stage where the fault started (AI SDLC §16).

| Return to stage | Reason | Change log entry |
| :--- | :--- | :--- |
| | | |

---

## 6. Sign-off (AI SDLC §13, G5)

| Role | Name | Date |
| :--- | :--- | :--- |
| Independent reviewer | | |
| Human approver | | |
