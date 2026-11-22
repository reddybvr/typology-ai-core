# Project Initiation Document — Typology AI Core

**Status:** Working draft for internal review. Timelines are placeholders pending sign-off.
**Document type:** Project Initiation
**Version:** 0.3 (adds §8 retention risk row and §9 Gate 6 retention decision — ADR-002)
**Last updated:** 2026-11-20
**Owner:** PM
**Depends on / cross-referenced by:** Project Charter, MVP Definition, Project Playbook, High-Level Design V2, PM Context (PM Context is designated source of truth for shared facts — see PM Context §0)

*For a full glossary of acronyms and terms used across this document set, see Playbook §9.*

---

#### 1. Background

Transaction-monitoring systems generate more AML alerts than analysts can review; the majority are false positives. Typology AI Core is proposed to automate first-pass (L1) alert research: gathering evidence, screening watchlists, scoring risk, and assigning each alert a disposition — False Positive, Medium (Hold) or Escalate — while guaranteeing that the AI never makes the final call, any red flag forces escalation, and any failure goes to Medium. Phase 1 recommends only; nothing is closed automatically.

---

#### 2. Objectives

* Deliver a working Phase 1 MVP proving the deterministic-core, agentic pipeline end-to-end on a controlled dataset, processing the monthly alert batch and producing a scored, evidenced recommendation for every alert.
* Establish the architectural and security pattern (Secure Enclave, tokenization, KMS-controlled reveal) needed to screen watchlists without exposing raw PII downstream.
* Validate the system's recommendations against analyst decisions on real alerts for a few months after the build.
* Produce a fundable Phase 2 plan: trained risk model, governed Business Rules Engine, full observability, production-scale throughput, and — once MRM approves — automatic closure of false positives in a live pilot inside one Tier-1 institution.

---

#### 3. Scope Statement

**In scope (Phase 1):**
* Monthly batch job that picks up newly loaded alerts and starts the agentic process (alerts are loaded into the DB by the existing process).
* Evidence gathering through fixed, versioned playbooks per alert type.
* Secure Enclave watchlist screening with match score, match type, list name and list version; free public sanctions files; AML SME test entries for PEP and adverse media.
* Pattern detection, placeholder risk scorer, deterministic routing (six-rule order) with fail-safe to Medium.
* Narrative generation from three configurable templates, with placeholders and deterministic grounding checks.
* Decision records, evidence (with hash) and step-level traces in PostgreSQL; 90-day retention; automated PII scan.
* L1 analyst UI showing evidence, score, red flags, recommendation and narrative.
* Golden alert dataset and evaluation harness, including injection test cases.

**Phase 2:**
* Trained/validated production risk model and shadow-mode promotion.
* Compliance-officer-editable Business Rules Engine (maker-checker, effective dating, backtesting, rollback).
* Langfuse / OpenTelemetry observability; long-term tiered storage.
* Automatic closure of false positives, after validation and MRM sign-off, with QA sampling of closed alerts.
* Analyst action capture (Approve / Reject / Correction Directive) and the L2 re-review loop.

**Out of scope:**
* Alert aging, SLAs and SAR filing deadlines — handled by existing functionality outside the agentic process.
* Kafka event streaming — considered only if alert frequency increases beyond monthly.
* Semantic typology similarity and pgvector (Phase 3).
* Portfolio- and region-level analytics (Phase 3).
* Expansion into sanctions screening or KYC-refresh triage (Phase 3).
* Multi-institution / multi-tenant support (Phase 3).

---

#### 4. Stakeholders

| **Stakeholder** | **Interest** |
| :--- | :--- |
| CEO | Strategic rationale, urgency, differentiation vs. buy |
| CFO | Build cost, run cost, ROI/payback, headcount impact, when savings arrive |
| CRO | Missed-laundering exposure, escalation recall, red-flag override and fail-safe integrity |
| CCO / MLRO | Regulatory defensibility, audit trail, retention, BRE governance |
| CTO | Architecture, buy-vs-build, vendor lock-in, integration effort |
| CISO | PII handling, key management, identity reveal controls, network boundary, hosting/DPA status |
| L1 Analysts | Evidence quality, narrative usefulness, day-to-day workflow |
| L2 / Senior Reviewers | Escalation quality, re-linked customer context, re-review workflow |
| AML SME / Business Analyst | Golden dataset, evidence playbooks, thresholds, narrative templates, watchlist test entries |
| Model Risk Management (MRM) | Validation methodology before automatic closure |

---

#### 5. Assumptions & Constraints

* MVP is scoped as reprioritized existing team capacity, not net-new hires.
* Alerts continue to be loaded monthly into the alert database by the existing process; the agentic process reads that table and never writes to it.
* The AML SME prepares golden alert data (inputs, expected disposition, expected reason, rule tested) before the coding agent starts each feature; synthetic or de-identified data is acceptable.
* The AML SME defines evidence playbooks, routing thresholds, watchlist match thresholds and narrative templates.
* No LLM vendor is finalized; production use is gated on private Virtual Private Cloud (VPC)/tenant hosting and a signed zero-retention Data Processing Agreement (DPA). Phase 1 starts on synthetic data with a sandbox endpoint.
* No paid watchlist sources in Phase 1.
* MRM is not engaged in Phase 1; Phase 1 validation is documented for MRM review before automatic closure.

---

#### 6. High-Level Timeline

| **Milestone** | **Target** |
| :--- | :--- |
| M0 — Alignment Gate (Phase 1 build decisions) | Complete (review decisions, 2026-10-31) |
| M1 — Evaluation Harness First (golden data before each feature) | Current phase, ongoing |
| M2 — Foundation (batch pickup, AlertState, orchestration, PostgreSQL, traces) | Current phase |
| M3 — Evidence (playbooks, hash, completeness check) | Current phase |
| M4 — Secure Enclave (match results, tokenization, key controls) | Current phase |
| M5 — Scoring & Routing (pattern signals, placeholder scorer, six-rule routing) | Current phase |
| M6 onward — Narrative, L1 UI, end-to-end validation | To be planned |
| Validation on real alerts | A few months after the Phase 1 build |
| MRM engagement | Before automatic closure |
| Phase 2 kickoff (trained model, BRE, full observability, auto-close) | Post-validation and sign-off |
| Phase 3 (expansion) | Only after Phase 1–2 core viability is proven |

---

#### 7. Budget Summary & Financial Principles

* **Phase 1 (MVP Delivery):** Implemented using reprioritized internal team capacity with zero net-new headcount additions; PostgreSQL only; free public watchlist files.
* **Phase 2 (Production Run-Rate):** Ongoing operational costs scale with volume, driven by LLM API usage, cloud infrastructure (PostgreSQL, observability, storage), and third-party watchlist/screening data providers.
* **Phase 2 Headcount Strategy:** Requires targeted net-new headcount across ML/AI Engineering, Systems/Infra Engineering, AML SME Domain Analysis, and Compliance/Audit Governance.
* **Capitalization & Payback Model:** Evaluated on either an ongoing operational run-rate or an upfront software capitalization model. Phase 1 payback comes from shorter research time per alert; the larger payback — reallocating L1 analyst capacity to L2 review and backlog clearance — follows automatic closure.

---

#### 8. Initial Risk Register

| **Risk** | **Mitigation** |
| :--- | :--- |
| Regulatory defensibility | Deterministic decision core, versioned rules, full decision records with every version recorded; no automatic closure in Phase 1; MRM sign-off and QA sampling before auto-close |
| Silent failure becoming a false negative | Evidence-completeness check; any failure → Medium (Hold), never FP; failure scenarios in the test suite |
| Hallucinated justification | LLM never supplies facts (placeholders); eight deterministic grounding checks; template fallback |
| Prompt injection via transaction text | Source text passed as delimited data; instruction-like content flagged; injection test cases; LLM has no tools |
| PII exposure | Secure Enclave fetches identity itself; keys stay in KMS; role-based KMS permissions; audit-logged identity reveal; PII in evidence masked |
| Batch completeness | Monthly batch job; reconciliation of alerts loaded vs. dispositioned |
| Record retention | 90-day full-detail retention with evidence hash; compact decision record kept 5–7 years (period set by Compliance; ADR-002) |
| Model drift | Continuous monitoring, automatic re-validation triggers, shadow-mode testing before promotion, rollback available (Phase 2) |
| Dataset representativeness | Golden data from the AML SME covering every alert type and edge cases; SME sign-off on methodology |
| L1 analyst resistance/disengagement as automated triage reduces manual review volume | Framed and communicated as capacity redeployment to L2/backlog work, not reduction; L1 involved in UI design and dataset curation; reskilling plan tied to the rollout of automatic closure |

---

#### 9. Governance Gates

**Before the Phase 1 build of each feature:**
1. **Golden data ready:** AML SME golden alerts for the feature exist before coding starts (AI SDLC Stage 1).
2. **Elevated concurrence:** Secure Enclave and PII work signed off by the Security Engineer; routing logic signed off by the AML SME.

**Before real customer data reaches the LLM:**
3. **Data Privacy & Endpoint Hosting:** LLM vendor hosting is confirmed within a private VPC/tenant, with a signed zero-retention DPA.

**Before automatic closure (Phase 2):**
4. **MRM Sign-Off & Contingency Fallback:** MRM sign-off on the validation methodology and the documented Phase 1 validation results. *If MRM requires a formal statistical power analysis rather than SME dataset sign-off, it will be incorporated into the auto-close approval conditions.*
5. **Auto-close controls:** Validation criteria met; blind QA sampling of auto-closed alerts in place.
6. **Retention decision:** Resolved 2026-11-17 (PM Context §2); Compliance to confirm the exact period (ADR-002).

**Before Phase 2 model work:**
7. **Vendor Cost Firming:** Watchlist/screening data provider quote obtained.
8. **Model Sourcing Decision:** Build vs. license for the production risk model.

---

#### 10. Next Steps

* **AML SME:** Prepare golden alert data, evidence playbooks, routing and match thresholds, narrative templates, and PEP / adverse-media test entries.
* **Security Engineer:** Design the enclave identity route, KMS key policy and re-link service with the reviewer.
* **Business Ops:** Confirm fully loaded cost per L1 alert today (analyst salary, daily capacity, current false-positive rate) — the validation baseline.
* **Finance:** Confirm ROI mechanisms for reallocating freed-up analyst capacity to L2 clearance.
* **Tech Lead/Architecture:** Align the High-Level Design V2 with the Phase 1 decisions; maintain the Hexagonal (ports-and-adapters) model-integration layer.
* **PM:** Close the open items in PM Context §2.
