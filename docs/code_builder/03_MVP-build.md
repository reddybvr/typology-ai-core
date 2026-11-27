# MVP Definition — Typology AI Core (Phase 1)

**Status:** Working draft. Placeholder scorer; recommendation only — nothing is closed; no live bank systems or real customer data at scale until the vendor gate clears.
**Document type:** MVP Scope
**Version:** 0.5
**Last updated:** 2026-11-26
**Owner:** Backend/Orchestration Engineer
**Depends on / cross-referenced by:** Project Charter, Project Initiation Document, Project Playbook, High-Level Design V2, AI SDLC Build Phase, PM Context (PM Context is designated source of truth for shared facts — see PM Context §0)

*For a full glossary of acronyms and terms used across this document set, see Playbook §9.*

---

#### 1. Goal

Build and validate the foundational **Typology AI Core** pipeline: pick up each monthly batch of alerts, research every alert automatically, and produce a scored, evidenced, explained recommendation — False Positive, Medium (Hold) or Escalate — for analysts to review. Phase 1 must **prove deterministic, reproducible evidence gathering, tokenized watchlist screening within a Secure Enclave, and deterministic, auditable routing with a fail-safe** — showing that the system escalates genuine risk, never turns a failure into a False Positive, never exposes raw PII downstream, and never relies on generative model judgment for scoring or routing. **Nothing is closed in Phase 1.**

---

#### 2. Success Bar

* **Automated Batch Execution:** End-to-end processing of the golden dataset and the monthly batch without manual intervention or runtime exceptions; alerts loaded = alerts dispositioned.
* **Auditability & Traceability:** One complete, machine-readable decision record per alert (`AlertState`) capturing evidence references and hash, match results, risk score, the rule that fired, the narrative, and every version used.
* **Security Boundary Verification:** Zero raw PII observable downstream of the Secure Enclave in PostgreSQL, checkpoints, traces, logs or LLM inputs.
* **Deterministic Guardrail Compliance:** 100% escalation on alerts with red flags (strong watchlist match, PEP, adverse media, or known laundering pattern), regardless of risk score.
* **Fail-safe Compliance:** 100% of failed or incomplete alerts routed to Medium, never FP.
* **Grounded Narratives:** Every narrative passes the grounding checks or falls back to the template; no model-supplied numbers, dates or amounts.

---

#### 3. Core Feature Capabilities (Phase 1 Build Steps)

##### Intake
* **Monthly Batch Intake (Step 0):**
  * The existing process loads the month's alerts into the alert database (unchanged; read-only for this system).
  * A new monthly batch job picks up newly added alerts and starts the agentic process for each one.
  * Batch run summary recorded (alerts picked up and dispositioned).

##### Core Platform Capabilities
* **State Management & Orchestration Skeleton (Step 1):**
  * `AlertState` schema carrying: `alert_id`, `trace_id`, `customer_link_token`, `encrypted_customer_id` + `key_id`, `evidence_ref` + `evidence_hash`, `playbook_version`, `screening_result` (match score, match type, list name, list version), `risk_score`, `pattern_signals`, `red_flags`, `routing_decision` (FP / Medium / Escalate), `rule_fired`, `justification`, `flags`, and version fields (scorer, ruleset, playbook, prompt, template, LLM model, watchlist date, pipeline). No encryption or decryption keys in state.
  * LangGraph stateful orchestration shell for node execution and state handoff, with checkpoints in PostgreSQL.
  * PostgreSQL store for decision records, evidence, screening results, narratives, step-level traces and batch summaries; full detail kept 90 days (long-term compact record: ADR-002).

##### Specialist Agent Capabilities
* **Data Researcher Agent (Step 2):**
  * Fixed, versioned **evidence playbook** per alert type (data sources, lookback period, accounts in scope, fields), defined by the AML SME. No LLM-driven tool selection.
  * Read-only API gateway integration for transaction history, account profiles, and prior alert context.
  * Evidence saved with its playbook version and a hash fingerprint.
  * Evidence-completeness check: any failed or empty playbook step → fail-safe (Medium). Unknown alert type → default playbook and Medium.
  * PII fields in evidence (counterparty and beneficiary names, account numbers, memo content) masked or tokenized before evidence leaves this step.
* **Secure Enclave Watchlist Screening (Step 3):**
  * Isolated compute boundary for sanctions, PEP, and adverse-media screening. The Data Researcher sends only the customer ID; the enclave fetches raw identity itself.
  * Returns match score, match type (exact / fuzzy / alias / transliteration), list name and list version; plus the customer linking token (HMAC) and encrypted ID. Raw PII is wiped from memory after each check.
  * Phase 1 lists: free public sanctions files (OFAC SDN, UN Consolidated, EU, UK HMT), refreshed before each monthly batch; PEP and adverse media from AML SME test entries.
  * Screening failure → Medium, never "No Hit".
* **AML Wrapper Specialist Agent (Step 4):**
  * Pattern signal computation (fan-out, fan-in, cycles, structuring) to populate `pattern_signals`.
  * Placeholder scorer (simple weighted formula) populating `risk_score`.
* **Narrative Generator Agent (Step 6):**
  * Three configurable, versioned templates — FP, Medium, Escalate — with alert-type sections; Escalate follows who / what / when / where / why / how.
  * The model writes findings and rationale only, using placeholders for every fact; code fills values from the evidence.
  * Structured output (`narrative_text`, `reason_codes[]`, `evidence_refs[]`) validated by eight deterministic grounding checks; on failure, retry once, then fill the same template from data fields only and flag it.
  * Source free text (memos, references, names) passed as delimited data; instruction-like content flagged as a possible injection attempt.
  * Phase 1 runs on synthetic / de-identified data with a sandbox LLM behind the model port until VPC hosting and DPA are confirmed.

##### Governance & Interface Capabilities
* **Deterministic Routing Logic (Step 5):**
  * Rule-based routing evaluated in the Orchestrator from fixed, versioned configuration; two score thresholds set by the AML SME (example 0.3 / 0.7).
  * Rule order, first match wins: (1) strong watchlist match or known laundering pattern → Escalate; (2) incomplete evidence or failure → Medium; (3) partial watchlist match → Medium; (4) above high threshold → Escalate; (5) between thresholds → Medium; (6) below low threshold, no flags, complete evidence → FP (recommendation only).
  * The rule that fired and the config version are recorded on each decision.
* **L1 Analyst UI (Step 7):**
  * Single-screen triage dashboard displaying alert queue, gathered evidence, match results, risk score, red flags, recommended disposition, narrative, and any error or injection flags.
  * Identity reveal for authorized analysts through the audit-logged re-link service.
* **End-to-End Pipeline Validation (Step 8):**
  * Automated validation pass against the golden dataset, then the monthly batch.

---

#### 4. Phase 1 Milestones

| **Milestone** | **Scope** | **Exit checks** | **Concurrence** |
| :--- | :--- | :--- | :--- |
| **M0 — Alignment Gate** | Build decisions settled (disposition mapping, fail-safe, playbooks, LLM role, PostgreSQL) | Recorded in PM Context §1.6 | Reviewer + Engineering Lead — Complete (2026-11-26)  |
| **M1 — Evaluation Harness First** | AML SME golden alerts (input, expected disposition, expected reason, rule tested) before each feature; 50–100 alerts plus 20–30 edge cases, growing over time | Tests exist before coding; coding agent can read but not change golden data | Standard |
| **M2 — Foundation** | Step 0 batch pickup, Step 1 AlertState, LangGraph, PostgreSQL, step-level traces, version stamping | Alerts loaded = alerts recorded; every record has versions and a full trace; no alert processed twice | Standard |
| **M3 — Evidence** | Step 2 playbooks, evidence hash, completeness check | Same evidence on re-run; blocked source → Medium; unknown type → Medium; hash mismatch detected on altered record; nothing written to source systems | Standard |
| **M4 — Secure Enclave** | Step 3 match results, tokenization, KMS controls, public lists and test entries | Match types detected with correct scores; routing by match strength; broken screening → Medium; zero raw PII outside the enclave; agents cannot decrypt | Elevated — Security Engineer |
| **M5 — Scoring & Routing** | Step 4 pattern signals and placeholder scorer; Step 5 six-rule routing | 100% red-flag escalation; 100% failures → Medium; dispositions match golden data; rule and config version recorded | Elevated — AML SME |
| **M6 onward** | Narrative (Step 6), L1 UI (Step 7), end-to-end validation (Step 8) | To be planned | — |

---

#### 5. Scope Boundaries (Out of Scope for Phase 1)

##### Model & Analytics Scope
* Trained/validated production risk model (uses placeholder scorer).
* Automatic closure of any alert (recommendation only).
* Semantic typology-similarity research, embedding-driven scoring, pgvector (Phase 3).
* Portfolio- or region-level analytics.

##### Platform & Governance Scope
* Compliance-officer-editable Business Rules Engine (BRE) UI (uses fixed, versioned configuration).
* Kafka event streaming (monthly batch job instead).
* Langfuse / OpenTelemetry observability stack and long-term tiered storage such as S3 Glacier (Phase 2). Phase 1 uses PostgreSQL only: full detail for 90 days, plus a compact decision record kept long-term (ADR-002).
* Analyst action capture (Approve / Reject / Correction Directive) and the L2 re-review loop (Correction Assistant Agent and narration-sufficiency judge).
* Automation-bias controls (taken up with UI requirements).
* MRM engagement (before automatic closure).

##### Integration & System Scope
* Paid watchlist-provider connections.
* Alert aging, SLAs and SAR deadlines (existing functionality).
* Multi-institution / multi-tenant support.
* Sanctions-screening or KYC-refresh expansion.

---

#### 6. Resource Allocation & Ownership

| **Role** | **Allocation** | **Owned Feature Modules** |
| :--- | :--- | :--- |
| **Backend / Orchestration Engineer** | 1.0 FTE | Batch intake, orchestrator hub, state schema, PostgreSQL store and routing logic (Steps 0, 1, 5); Step 6 — orchestration integration & state handoff |
| **Agent / Integration Engineer** | 1.0 FTE | Data Researcher playbook engine, read-only API gateway, pattern signals and scorer (Steps 2, 4); Step 6 — templates, placeholders, grounding checks and injection controls |
| **Security Engineer** | 0.5 FTE (Time-boxed) | Secure Enclave, tokenization, KMS key policy and re-link service (Step 3) |
| **Frontend / UI Engineer** | 0.5 FTE (Back-loaded) | L1 Analyst triage dashboard (Step 7) |
| **AML SME / Business Analyst** | 0.5 FTE | Golden dataset (M1, ongoing), evidence playbooks, routing and match thresholds, narrative templates, PEP / adverse-media test entries, validation sign-off (Step 8) |

*Note: Step 6 (Narrative Generator Agent) spans two disciplines and is split explicitly above — the Agent/Integration Engineer owns templates, placeholders and validation, while the Backend/Orchestration Engineer owns integrating that output into the Orchestrator's state handoff.*

---

#### 7. Key Assumptions & Dependencies

* Golden alert data from the AML SME is ready before the coding agent starts each feature (AI SDLC Stage 1).
* Evidence playbooks are written by the AML SME before M3 coding starts; thresholds before M4/M5.
* The existing process loads monthly alerts into the alert database; read access to that table is granted.
* Read-only API gateway access (or mocked equivalent) for transaction and profile data.
* Public sanctions list files available for download into the enclave.
* A stubbed/placeholder risk-scoring endpoint.
* A sandbox LLM endpoint (or stub adapter) for synthetic data until the VPC/DPA gate clears.
* Mandatory Phase 1 implementation of the Secure Enclave pattern (raw PII restricted exclusively to Step 3).

---

#### 8. Exit Criteria

1. End-to-end pipeline execution over the golden dataset without manual intervention; alerts loaded = alerts dispositioned.
2. One machine-readable decision record per alert, including the rule fired and every version used.
3. Zero raw PII observable downstream of Step 3 in PostgreSQL, checkpoints, traces, logs or LLM inputs.
4. 100% escalation on red flags, and 100% of failures routed to Medium, never FP.
5. Same evidence and same disposition on re-run of the same alert.
6. Every narrative passes the grounding checks or uses the flagged template fallback.
7. L1 Analyst UI displaying live pipeline output, with no alert closed by the system.
