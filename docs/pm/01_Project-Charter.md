# Project Charter — Typology AI Core

**Status:** Working draft for internal review. Figures are targets/projections, not audited results.
**Document type:** Project Charter
**Version:** 0.3 (adds §11 long-term retention decision — ADR-002)
**Last updated:** 2026-11-20
**Owner:** PM / Project Sponsor
**Depends on / cross-referenced by:** Project Initiation Document, MVP Definition, Project Playbook, High-Level Design V2, PM Context (PM Context is designated source of truth for shared facts — see PM Context §0)

---

#### Executive Summary

Typology AI Core automates first-level AML alert research — gathering evidence, screening watchlists, scoring risk, and assigning every alert a disposition (False Positive, Medium, or Escalate) through fixed, auditable rules, never model judgment. In Phase 1 the system **recommends only: it closes nothing, and every alert goes to an analyst for review**; automatic closure of false positives comes later, after months of validation and Model Risk Management (MRM) sign-off. Any red flag forces escalation regardless of score, and any system failure sends the alert to Medium, never to False Positive — a wrongly closed alert could mean a missed Suspicious Activity Report (SAR). Raw Personally Identifiable Information (PII) exists in one place for one purpose — the Secure Enclave, for the length of a screening check. The LLM writes the explanation after a rule has already decided; it never scores, never routes, and never supplies a number.

*For a full glossary of acronyms and terms used across this document set, see Playbook §9.*

---

#### 1. Purpose

This charter authorizes and frames **Typology AI Core**, an agentic AI system that automates first-level (L1) triage of anti-money-laundering (AML) alerts, and defines the vision, guardrails, and success criteria against which the initiative will be evaluated.

---

#### 2. Vision

Redefine first-line AML alert investigation by giving every compliance team an agentic system that reasons like a trained analyst — transparently, auditably, and fast enough to keep pace with real alert volume. Explainability is central: every disposition carries a plain-English reason an analyst, reviewer, or regulator can independently verify against the evidence — a traceable chain from raw evidence to red flags to outcome.

---

#### 3. Mission

Build an agentic AML triage component that reads each alert, gathers the evidence a human analyst would, and produces a fast, evidenced, auditable disposition. Phase 1 delivers that research and recommendation to analysts for every alert; once accuracy is proven and approved, the system will automatically close safe false positives and route genuine risk straight to the right human reviewer.

---

#### 4. Problem Statement

Transaction-monitoring systems generate far more alerts than L1 analysts can review, and the large majority turn out to be false positives. Today, an analyst manually pulls transaction history, checks watchlists, and forms a judgment for each alert — slow, repetitive, and does not scale with alert volume or regulatory expectations.

---

#### 5. Opportunity

Fast-track the L1 investigation workflow into a single deterministic-core, AI-assisted pipeline that gathers evidence, screens watchlists, scores risk, and dispositions every alert automatically — while keeping every decision fully explainable and auditable, not only to regulators but to all internal stakeholders.

---

#### 6. Target Users / Stakeholders

| **Group** | **Role in the System** |
| :--- | :--- |
| **L1 AML Analysts** | Primary daily users of the L1 UI; in Phase 1 they review every alert with the system's evidence, score and recommendation |
| **L2 / Senior Reviewers** | Currently handle escalations with no pre-filtering; receive a pre-filtered, evidenced queue |
| **Compliance Leadership & MLROs** | Need a consistent, auditable, regulator-defensible triage standard |
| **Tier-1 FI Risk & Technology Teams** | Buyers/integrators responsible for deployment and governance sign-off |
| **C-Suite (CEO, CFO, CRO, CCO, CTO/CISO)** | Funding and risk-acceptance decision-makers |

---

#### 7. Value Proposition

* **Consistency** — The same triage standard applied to every alert; the same alert type is always researched the same way (fixed evidence playbooks).
* **Speed** — Evidence gathering, screening and a draft narrative completed for every alert before an analyst opens it.
* **Safety** — Deterministic red-flag rules ensure a genuinely suspicious alert is never recommended for closure; failures go to Medium, never False Positive.
* **Auditability** — A complete, machine-readable decision record per alert, with every version used recorded, defensible to a regulator.
* **Configurability** — Thresholds and typology rules versioned and approved by the AML SME in Phase 1; editable by compliance officers via a governed Business Rules Engine (Phase 2), without an engineering release.

---

#### 8. Non-Negotiable Guardrails

1. **The AI never makes the final call.** The model produces a probabilistic risk score; fixed, versioned, auditable rules turn it into a disposition. In Phase 1 every disposition is a recommendation reviewed by an analyst.
2. **Any red flag forces escalation**, regardless of the risk score produced. A strong sanctions match, PEP hit, adverse media, or known laundering pattern always wins.
3. **Failures never become False Positives.** Missing evidence, a failed step or a failed screening sends the alert to Medium (Hold) with the error reason, never to False Positive.
4. **No raw PII outside the Secure Enclave.** Watchlist screening runs inside a secure, ephemeral enclave that briefly accesses raw PII solely to execute the check; only tokenized identifiers and the match results (score, type, list, version) leave the enclave. Encryption keys never leave the key management service, and identity is revealed only to authorized analysts, with every reveal logged.
5. **Read-only, non-destructive by design.** The system never writes to, updates, or deletes source-system data.
6. **No ground-truth leakage.** Evaluation labels used to measure accuracy are never shown to the system at decision time.
7. **The LLM never supplies facts.** Numbers, dates and amounts in every narrative come from the evidence through placeholders; deterministic checks reject anything else.

---

#### 9. Success Metrics (KPIs)

KPIs are measured by stage. Volume-reduction targets apply only after automatic closure is approved.

| **Stage** | **Metric** | **Target** |
| :--- | :--- | :--- |
| **Phase 1 — pipeline quality** | Red-flag escalation on the test suite | 100% |
| | Failures routed to Medium, never FP | 100% |
| | Raw PII in logs, traces or LLM inputs | 0 |
| | Decision records complete with all versions | 100% |
| | Narrative grounding pass rate | e.g., ≥ 95% |
| | Batch reconciliation (alerts loaded = alerts dispositioned) | 100% |
| **Phase 1 — validation on real data** | Agreement between system disposition and analyst view | Target to be agreed |
| | System FP recommendations judged suspicious by analysts | Very low; target to be agreed |
| | Analyst research time per alert vs. baseline | e.g., ≥ 50% reduction |
| **After auto-close is approved** | Reduction in alerts requiring manual L1 review | 60–80% |
| | Miss rate in QA sample of auto-closed alerts | Near 0%, with confidence bounds agreed with MRM |
| **All stages** | Auditability | One complete, machine-readable decision record per alert |

Baseline metrics (alert volume, cost per alert, research time per alert, current false-positive rate) are to be captured before validation starts.

---

#### 10. Scope at a Glance

| **Phase** | **Goal** | **Status** |
| :--- | :--- | :--- |
| **Phase 1 — MVP** | Build the agentic process end to end on a controlled dataset with a placeholder scorer: score and recommend for every alert, close nothing | Active Phase |
| **Validation** | Run Phase 1 on real alerts for a few months; compare system recommendations with analyst decisions | After Phase 1 build |
| **Phase 2 — Enterprise** | Trained model, governed BRE, full observability, production scale; automatic closure once MRM approves | Roadmap Only |
| **Phase 3 — Expansion** | Portfolio/region analytics, semantic typology similarity, new alert types, multi-institution support | Deliberately Deferred |

---

#### 11. High-Level Risks & Mitigations

* **Regulatory Defensibility of Automated Closures:**
  * *Mitigation:* No automated closure in Phase 1. Before auto-close: validation criteria, months of recommendation-versus-analyst data, blind QA sampling of auto-closed alerts, and MRM sign-off. Decisions governed by a deterministic core, versioned rules and full decision records.
* **Hallucinated Narrative Justifications:**
  * *Mitigation:* The LLM never writes facts — placeholders filled from evidence; eight deterministic grounding checks; standard templates per disposition; template fallback if checks fail. The narrative never affects score or disposition.
* **Prompt Injection via Transaction Text:**
  * *Mitigation:* Wire memos, references and names passed to the LLM only as delimited data; instruction-like content flagged; injection test cases in the evaluation harness; the LLM has no tools and cannot change routing.
* **PII Exposure & Data Privacy:**
  * *Mitigation:* The Secure Enclave confines raw PII to the screening step and fetches identity itself. Keys stay in KMS; KMS permissions by role; identity reveal only through an audit-logged service for authorized analysts; PII in evidence masked.
* **Batch Throughput & Completeness:**
  * *Mitigation:* Monthly batch job with parallel processing up to a fixed limit; fail-safe routing; reconciliation of alerts loaded versus dispositioned. Event streaming considered only if alert frequency increases.
* **Record Retention:**
  * *Mitigation:* 90-day retention in Phase 1 with an evidence hash saved at decision time; a compact decision record kept long-term (5–7 years, period set by Compliance), in line with BSA record-keeping.
* **Model Drift Over Time:**
  * *Mitigation:* Continuous drift monitoring against baseline, automated re-validation triggers, shadow-mode testing prior to model promotion, and instant rollback capabilities (Phase 2).
* **Evaluation Dataset Representativeness:**
  * *Mitigation:* Golden alert data prepared by the AML SME before each feature is built, covering every alert type and edge cases; stratified sampling and SME sign-off on methodology.
* **L1 Analyst Adoption & Workforce Impact:**
  * *Mitigation:* Early and transparent communication that automation targets false-positive clearance, not headcount reduction — freed L1 capacity is redeployed to L2 investigation support and backlog clearance (per §12 ROI framing). L1 analysts are involved in UI design and evidence-quality feedback rather than receiving the system as a finished mandate, and a reskilling/role-transition plan accompanies the rollout of automatic closure.

---

#### 12. Funding Overview & Financial Principles

* **Phase 1 (MVP Delivery):** Capitalizes on reprioritized internal team capacity to deliver the agentic process without net-new headcount additions. No paid watchlist sources in Phase 1 (free public sanctions lists; test entries for PEP and adverse media).
* **Phase 2 (Production Run-Rate):** Sustained operational costs scale with alert volume and platform usage, comprising cloud infrastructure, Large Language Model API consumption, and third-party watchlist screening data integration.
* **Phase 2 Delivery Strategy:**
  * *Internal Execution Model:* Supported by a core recurring run cost and targeted additions to existing engineering and domain teams.
  * *Turnkey Capitalized Model:* Optional upfront software capitalization offset by multi-year operational efficiencies.
* **Specialized Operational Support:** Requires cross-functional resource allocation across Machine Learning/AI Engineering, Platform Infrastructure, AML Domain Expertise, and Compliance/Audit Governance.
* **Value Realization & ROI:** Phase 1 value comes from shorter analyst research time per alert. After auto-close is approved, ROI is driven by the automated clearance of high-confidence false positives, allowing L1 capacity to be reallocated toward complex L2 investigations and backlog reduction.

---

#### 13. Approval Status

This charter, and the documents that follow it, are **working drafts for internal review**. No figure in this set should be represented as final or audited until sign-off is obtained from: AML SME/Business Analyst (dataset, thresholds, playbooks, templates), Security Engineer (Secure Enclave and PII controls), Compliance/Audit Liaison (retention & audit trail), Finance (funding ask), and — before automatic closure — Model Risk Management (validation methodology).
