# Project Playbook — Typology AI Core

**Purpose:** The operational reference — architecture, workflow, agent responsibilities, governance rules, and a ready-to-use Q&A bank for executive briefing and ongoing stakeholder communication.

**Document type:** Playbook
**Version:** 0.3 (adds §6/§8 long-term retention decision — ADR-002)
**Last updated:** 2026-11-20
**Owner:** PM (maintained jointly with Backend/Orchestration Engineer and AML SME)
**Depends on / cross-referenced by:** Project Charter, Project Initiation Document, MVP Definition, High-Level Design V2, PM Context (PM Context is designated source of truth for shared facts — see PM Context §0)

---

#### 1. Workflow at a Glance

**Phase 1 (recommendation only — nothing is closed):**

Existing process loads the month's alerts into the alert database
→ monthly batch job picks up newly added alerts and starts the agentic process for each
→ Data Researcher gathers evidence using the playbook for the alert type (evidence saved with hash)
→ Secure Enclave screens watchlists (match score, type, list, version) and returns tokens
→ evidence-completeness check (any failure → Medium)
→ AML Wrapper Specialist computes pattern signals and the risk score
→ Orchestrator applies deterministic routing → **FP / Medium / Escalate** recommendation
→ Narrative Generator fills the template for that disposition (grounding checks, template fallback)
→ decision record saved in PostgreSQL → **every alert shown to an analyst** on the L1 dashboard

**After validation and MRM sign-off (Phase 2):**
FP recommendations become automatic closures, with blind QA sampling of closed alerts; Medium and Escalate always go to a human.
If escalated or held → L2 reviews with re-linked customer context → may push back for re-review → Correction Assistant + narration-sufficiency judge engage.

---

#### 2. Agent Responsibilities

| **Agent** | **Reads** | **Writes** | **Never does** |
| :--- | :--- | :--- | :--- |
| **L1 Orchestrator** | Full AlertState | `red_flags`, `routing_decision`, `rule_fired`, `flags` | Never decides via model judgment — fixed, versioned rules only |
| **Data Researcher Agent** | Read-only API gateway, evidence playbook | `evidence_ref`, `evidence_hash`, `playbook_version`; writes `customer_link_token`, `encrypted_customer_id` and `screening_result` returned by the enclave | Never chooses what data to fetch with an LLM; never handles raw identity (sends only the customer ID to the enclave) |
| **Secure Enclave** *(service, not an agent)* | Customer ID; customer system (dedicated read-only route); watchlist files | Returns match results and tokens to the Data Researcher | Never writes to the database; never lets raw PII leave the enclave |
| **AML Wrapper Specialist Agent** | Evidence + screening result | `risk_score`, `pattern_signals` | Never decides what constitutes a red flag (Orchestrator applies thresholds) |
| **Narrative Generator Agent** | Disposition, red flags, evidence, template | `narrative_text`, `reason_codes[]`, `evidence_refs[]`, `template_version` | Never writes a number, date or amount (placeholders only); never invents a claim not grounded in `evidence_refs`; never affects score or disposition |
| **Correction Assistant Agent** *(Phase 2, L2-triggered)* | L2 push-back | Proposed evidence fixes | Never re-scores directly — corrected evidence re-enters the Wrapper Agent |
| **Narration-sufficiency judge** *(Phase 2, L2-triggered)* | Re-review request | Sufficient / needs-re-narration (capped at 1 retry) | Never writes to `risk_score`, `red_flags`, or `routing_decision` |

**L2 Re-Review Escalation Path (Phase 2 placeholder):** If the narration-sufficiency judge returns "needs re-narration" a second time (i.e., the single retry is exhausted and the narrative is still judged insufficient), the alert is automatically routed to a designated senior human reviewer queue rather than looping further or defaulting to any automated disposition. *(Exact routing target, SLA, and whether this counts as a distinct `review_status` value are open decisions for Phase 2 design.)*

---

#### 3. AlertState Schema

**Identity & tracing:** `alert_id`, `batch_id`, `trace_id`, `customer_link_token` (HMAC, same for every alert of a customer), `encrypted_customer_id`, `key_id` (reference to the KMS key — **keys themselves are never in state**)

**Evidence:** `evidence_ref`, `evidence_hash`, `playbook_version`, `evidence_complete`

**Screening:** `screening_result` — list of matches, each with `match_score`, `match_type` (exact / fuzzy / alias / transliteration), `list_name`, `list_version`

**Scoring & routing:** `risk_score`, `pattern_signals`, `red_flags`, `routing_decision` (FP / Medium / Escalate), `rule_fired`

**Narrative:** `justification` (`narrative_text`, `reason_codes[]`, `evidence_refs[]`), `template_version`, `grounding_result`, `narrative_fallback`

**Flags:** `flags` (e.g., system error with reason code, no playbook for alert type, possible injection attempt)

**Versions:** `scorer_version`, `ruleset_version`, `playbook_version`, `prompt_version`, `template_version`, `llm_model_id`, `watchlist_snapshot_date`, `pipeline_version`

**Phase 2:** `review_status`, `corrected_evidence`, `narration_sufficiency`

`evidence_ref` is a **pointer** into the `alert_evidence` store, not the evidence itself — keeps in-flight state small. The `evidence_hash` saved at decision time proves which evidence was used.

---

#### 4. The Secure Enclave Pattern

1. **Customer ID in, identity fetched inside** — the Data Researcher sends only the customer ID; the enclave fetches name, date of birth and address itself over a dedicated read-only route.
2. **Watchlist execution** inside the enclave. Phase 1 lists: free public sanctions files (OFAC SDN, UN Consolidated, EU, UK HMT) refreshed before each monthly batch; PEP and adverse media from AML SME test entries.
3. **Match result generated** — match score, match type, list name and list version for each potential match.
4. **Tokenization & handoff** — only the linking token (HMAC), the encrypted ID and the match results leave the enclave. Raw PII is wiped from memory after each check.

**Key management:** keys never leave KMS. Enclave — encrypt and hash only; re-link service — decrypt only; agents, LLM and logs — no KMS access.

**Identity reveal:** through a separate, access-controlled re-link service, available to authorized **L1 and L2 analysts** on demand — never to AI components. Every reveal is logged in `pii_reveal_log` (analyst ID, alert ID, timestamp, reason).

**Evidence PII:** counterparty and beneficiary names, account numbers and memo content are masked or tokenized before evidence leaves the Data Researcher.

---

#### 5. Routing Rules (Deterministic, Non-Negotiable)

The model produces a probabilistic risk score; these rules turn it into a disposition. Rules are evaluated in order — **first match wins**.

| **Order** | **Condition** | **Disposition** |
| :--- | :--- | :--- |
| 1 | Strong watchlist match (e.g., score ≥ 0.90, or exact name + date of birth), PEP, adverse media, or known laundering pattern | **Escalate** — always, regardless of score |
| 2 | Incomplete evidence, or any step failed (data source, enclave, scorer) | **Medium (Hold)** — with error reason; never FP |
| 3 | Partial watchlist match (e.g., 0.70–0.89) | **Medium (Hold)** — analyst compares customer and list entry side by side |
| 4 | Score above the high threshold (e.g., > 0.7) | **Escalate** |
| 5 | Score between the thresholds (e.g., 0.3–0.7) | **Medium (Hold)** |
| 6 | Score below the low threshold (e.g., < 0.3), no flags, complete evidence | **FP (Auto-Close candidate)** — recommendation only in Phase 1 |

Threshold values are examples; the AML SME sets them (match thresholds can differ by list). In Phase 1 thresholds live in fixed, versioned configuration; every change is logged, approved by the AML SME and version-stamped. In Phase 2 they move to a compliance-officer-editable Business Rules Engine (BRE) with maker-checker approval, effective dating, backtesting against past alerts, role restrictions and rollback.

---

#### 6. Observability, Architecture & Retention

* **Phase 1 — PostgreSQL only:** decision records, evidence (with hash), screening results, narratives and grounding results, step-level traces (each step, timing, LLM call, errors) and batch run summaries, all linked by `trace_id`. Automated scan confirms no raw PII outside the enclave.
* **Phase 2:** Langfuse (LLM prompts, completions, token usage, latency) and OpenTelemetry (spans across tool calls), dashboards, high availability.
* **Hexagonal Model Integration Layer:** Orchestrator and specialist agents access LLMs via an internal "model port" interface. Provider implementations (Azure OpenAI, Bedrock) act as swappable adapters, preventing vendor lock-in. Phase 1 starts with a sandbox endpoint on synthetic data.
* **Retention (Phase 1):** 90 days in PostgreSQL; the evidence hash saved at decision time proves which evidence was used. A compact, append-only decision record is kept long-term (5–7 years; period set by Compliance) — see PM Context §2.

---

#### 7. Model Governance

* Phase 1 uses a placeholder scorer (simple weighted formula).
* Golden alert data is prepared by the AML SME before each feature is built; the coding agent may read but not change it.
* **Promotion process (Phase 2):** Candidate model runs in **shadow mode** (parallel to live model, without affecting real decisions) → versioning → rollback capability.
* **Drift-triggered re-validation (Phase 2):** Automatic re-checking if real-world performance slips.
* **No ground-truth leakage:** Evaluation labels are never shown to the system at decision time.
* **MRM:** engaged before automatic closure; reviews the documented Phase 1 validation.

---

#### 8. Stakeholder Q&A Bank

##### Pillar 1 — Financial & Cost Principles
* **Q: How are ongoing Large Language Model API costs managed?**
  *A:* LLM usage is constrained to narrative generation; scoring and routing never touch the model. API expenses scale directly with monthly alert volume and token density.
* **Q: What components make up the infrastructure footprint?**
  *A:* Phase 1 runs on PostgreSQL only (records, evidence, traces) with free public watchlist files. Phase 2 adds observability tooling (Langfuse/OpenTelemetry), long-term storage and paid watchlist data.
* **Q: What drives the system's financial ROI?**
  *A:* In Phase 1, shorter research time — every alert arrives pre-researched. After auto-close is approved, the automated clearance of high-confidence false positives lets L1 capacity move to complex L2 investigations and backlog reduction.

##### Pillar 2 — Governance & Data Risk
* **Q: Does the system close alerts on its own?**
  *A:* Not in Phase 1. Every alert gets a recommendation and goes to an analyst. Automatic closure of false positives comes only after months of validation and MRM sign-off, with QA sampling of closed alerts.
* **Q: How does the Secure Enclave execute watchlist checks without exposing PII?**
  *A:* The enclave receives only a customer ID, fetches identity itself, screens it, and returns tokens plus match results (score, type, list, version). Raw PII is wiped and never leaves the enclave; keys never leave KMS.
* **Q: What happens if a data source or screening fails?**
  *A:* The alert goes to Medium (Hold) with the error reason — never to False Positive.
* **Q: How will compliance officers update thresholds?**
  *A:* Phase 1: thresholds are versioned configuration changed only with AML SME approval. Phase 2: a governed BRE with maker-checker approval, backtesting and rollback; every change versioned and logged.
* **Q: Can we reconstruct a past decision?**
  *A:* Every decision records the rule that fired and every version used; the evidence hash proves which evidence was used. Phase 1 keeps full detail for 90 days and a compact decision record (rule fired, versions, evidence hash, narrative) for 5–7 years.

##### Pillar 3 — Engineering & Architecture
* **Q: How do we stop the LLM inventing facts?**
  *A:* The LLM never writes numbers, dates or amounts — it uses placeholders filled from the evidence. Eight deterministic checks validate every narrative; on failure, the template is filled from data fields only.
* **Q: Could text in a wire memo manipulate the LLM?**
  *A:* Memo text is passed only as delimited data, instruction-like content is flagged, injection cases are tested, and the LLM has no tools and cannot change routing.
* **Q: Why not just buy an incumbent platform?**
  *A:* Incumbent agentic solutions are narrow at launch (often structuring-only) and consortium-dependent. Our differentiator is a deterministic-core-first design with full auditability built in from day one.
* **Q: How quickly can we swap the LLM if pricing changes?**
  *A:* The Hexagonal architecture isolates LLM calls behind a "model port" interface. Swapping providers requires updating the adapter layer without changing orchestration or prompt logic.

##### Pillar 4 — Security & Governance
* **Q: Which LLM endpoint are we using and how is data protected?**
  *A:* Evaluating Azure OpenAI vs. Anthropic on AWS Bedrock under two mandatory conditions: private VPC/tenant hosting and a signed zero-retention DPA. Until both are verified, Phase 1 uses synthetic data on a sandbox endpoint.
* **Q: Has MRM reviewed the validation approach?**
  *A:* MRM is engaged before automatic closure and reviews the documented Phase 1 validation. If MRM requires formal statistical power analysis over SME sign-off, it becomes a condition of the auto-close approval.

---

#### 9. Glossary

| **Term** | **Meaning** |
| :--- | :--- |
| **FP (False Positive)** | Disposition for low-risk alerts with no flags and complete evidence; an auto-close candidate, recommendation only in Phase 1 |
| **Medium (Hold)** | Disposition for alerts needing analyst review: score between thresholds, partial watchlist match, or any failure |
| **Escalate** | Disposition for high scores or any red flag; goes to L2 |
| **Fail-safe** | Rule that any failure or incomplete evidence routes to Medium, never FP |
| **Evidence playbook** | Fixed, versioned list of what evidence to gather for an alert type, defined by the AML SME |
| **Golden data** | AML SME-labeled test alerts with expected disposition and reason, prepared before each feature is built |
| **Grounding checks** | Deterministic checks that every fact in a narrative comes from the evidence |
| **Linking token** | Keyed hash (HMAC) of the customer ID; the same for every alert of a customer |
| **Re-link service** | The only service allowed to decrypt identity, for authorized analysts, with every reveal logged |
| **PEP** | Politically-Exposed Person |
| **SAR** | Suspicious Activity Report |
| **BRE** | Business Rules Engine |
| **MRM** | Model Risk Management |
| **DPA** | Data Processing Agreement |
| **VPC** | Virtual Private Cloud |
| **PII** | Personally Identifiable Information |
| **KMS** | Key Management Service |
| **HMAC** | Keyed hash function used to create the linking token |
| **Shadow mode** | Running a candidate model in parallel with the live model without affecting real decisions to compare accuracy before promotion |
| **Drift-triggered re-validation** | Automatic re-checking of a model if real-world performance slips |
| **Ground-truth leakage** | Evaluation labels shown to the system at decision time (strictly forbidden) |
| **Gray zone** | Risk scores between the two thresholds, routed to Medium (Hold) |
| **Hexagonal architecture** | Ports-and-adapters pattern isolating core logic from swappable external dependencies |
