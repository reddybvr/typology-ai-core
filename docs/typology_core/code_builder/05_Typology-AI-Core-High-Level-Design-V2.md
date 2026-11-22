**TYPOLOGY AI CORE**

**High-Level Design**

**Version:** 0.4 (adds §3a/§3e long-term retention decision — ADR-002)
**Last updated:** 2026-11-20
**Owner:** Tech Lead / Architecture
**Depends on / cross-referenced by:** MVP Definition, Project Playbook, PM Context (source of truth for shared facts — see PM Context §0 and §1.6)

*To move from our agreed-upon design to a fully fleshed-out System Architecture Document, execute against the 5 technical tracks below.*

***Interim Note : Sections 1 and 2 are fully specified; sections 3-5 remain as directives pending further work.***

> **Phase 1 alignment (2026-10-31).** This version applies the decisions from *Typology AI Core — Review Findings and Agreed Decisions*:
> - **Recommendation only.** Every alert is scored and dispositioned FP / Medium / Escalate; nothing is closed. Auto-close only after validation and MRM sign-off.
> - **Monthly batch, no Kafka.** The existing process loads alerts into the DB; a monthly batch job starts the agentic process. Kafka topics (§3) are Phase 2+, only if alert frequency increases.
> - **PostgreSQL only.** All records and step-level traces in PostgreSQL, 90-day retention. OpenTelemetry/Langfuse and Glacier tiering (§3) are Phase 2.
> - **pgvector out of Phase 1.** `typology_embeddings` and `narrative_precedents` (§3) are Phase 3.
> - **Secure Enclave.** Match results replace Hit/No Hit; the enclave fetches identity itself; keys never leave KMS; public watchlist files in Phase 1.
> - **Narrative.** Templates per disposition, placeholders, grounding checks, template fallback instead of halting.
> - **Shadow mode and drift (§4)** are Phase 2.
>
> **Diagram note:** the diagram shows the Data Researcher converting natural-language requests into queries. In Phase 1 the Data Researcher follows fixed, versioned evidence playbooks; no LLM chooses what data to fetch. The "Vector Database" in the diagram is Phase 3.

<img src="Typology-AI-Core-HLD-diagram.png" style="width:6.5in;height:3.52778in" />

# **1. Core Agentic Orchestration (LangGraph & Schemas)**

## **1a. State & Node Contract - AlertState Schema**

Formalized with types and explicit node ownership:

```
AlertState {
// Identity & tracing
alert_id: string // written by: batch job (on pickup)
batch_id: string // written by: batch job (on pickup)
trace_id: string // written by: batch job (on pickup); links all records and step traces for this run
customer_link_token: string // written by: Data Researcher (returned by enclave); HMAC of customer ID, same for every alert of a customer
encrypted_customer_id: bytes // written by: Data Researcher (returned by enclave); decryptable only by the re-link service
key_id: string // written by: Data Researcher (returned by enclave); reference to the KMS key — never the key itself
// NOTE: encryption_key / decryption_key removed — keys never leave KMS and never travel in state or checkpoints

// Evidence
evidence_ref: string // written by: Data Researcher (pointer, not payload)
evidence_hash: string // written by: Data Researcher (hash of the evidence used, saved at decision time)
evidence_complete: boolean // written by: Data Researcher (completeness check)
screening_result: [ { // written by: Data Researcher (returned by enclave)
  match_score: float [0,1]
  match_type: "exact" | "fuzzy" | "alias" | "transliteration"
  list_name: string // e.g. OFAC_SDN, UN, EU, UK_HMT, PEP, ADVERSE_MEDIA
  list_version: string // list publication date
} ]
screening_status: "completed" | "failed" // written by: Data Researcher

// Scoring
risk_score: float [0,1] // written by: AML Specialist
pattern_signals: { // written by: AML Specialist
fan_out_count: int
fan_in_count: int
cycle_detected: boolean
structuring_signal: boolean
}
red_flags: string[] // written by: Orchestrator (derived from pattern_signals + screening_result via versioned rules)

// Routing
routing_decision: "fp" | "medium" | "escalate" // written by: Orchestrator; recommendation only in Phase 1
rule_fired: string // written by: Orchestrator (which of the six routing rules decided)

// Narrative
justification: { // written by: Narrative Generator
narrative_text: string
reason_codes: string[]
evidence_refs: string[]
}
grounding_result: { passed: boolean, failed_check: int | null } // written by: Narrative Generator
narrative_fallback: boolean // written by: Narrative Generator (true if template filled from data fields only)

// Flags
flags: string[] // written by: Orchestrator / any node — e.g. SYSTEM_ERROR:<reason>, NO_PLAYBOOK, POSSIBLE_INJECTION

// Versions (written by the node that used them)
scorer_version, ruleset_version, playbook_version, prompt_version, template_version,
llm_model_id, watchlist_snapshot_date, pipeline_version: string

// Review lifecycle — Phase 2
review_status: "pending" | "closed" | "under_review" | "finalized" // written by: Orchestrator / L2 human action
corrected_evidence: string | null // written by: Correction Assistant (re-review only)
narration_sufficiency: "sufficient" | "needs_renarration" | null // written by: narration-sufficiency judge (re-review only)
}
```

*Open item:* the earlier draft listed `f(alert_id+UUID)` as an internal identifier. Its purpose and owner are to be defined; until then `alert_id` + `batch_id` + `trace_id` identify each run.

*To add:* state transitions for each node.

Node ownership rule, stated explicitly for the spec: each node has a write allowlist - Data Researcher may only write customer_link_token, encrypted_customer_id, key_id, evidence_ref, evidence_hash, evidence_complete, screening_result, screening_status and playbook_version. AML Specialist may only write risk_score, pattern_signals and scorer_version. Narrative Generator may only write justification, grounding_result, narrative_fallback, prompt_version, template_version and llm_model_id. The Orchestrator owns red_flags, routing_decision, rule_fired, ruleset_version and flags - everything derived from applying the versioned rules. This allowlist should be enforced in code (a schema-validation wrapper on every node's return), not just convention - otherwise the deterministic-core guarantee is only a comment, not a control.

## **1b. Node I/O Contracts**

For each specialist agent, the input is always a read (not receive) from shared AlertState - reinforcing the hub topology, not agent-to-agent handoff:

| **Node**               | **Reads from AlertState**                                         | **Produces (return payload)**                                                                                     | **Precondition to run**       |
|------------------------|-------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|-------------------------------|
| Data Researcher        | alert_id (+ alert type → playbook)                                | {customer_link_token, encrypted_customer_id, key_id, evidence_ref, evidence_hash, evidence_complete, screening_result, screening_status, playbook_version} | alert_id exists               |
| AML Specialist         | evidence_ref, screening_result                                    | {risk_score, pattern_signals, scorer_version}                                                                     | Data Researcher has completed |
| Orchestrator (routing) | pattern_signals, screening_result, screening_status, evidence_complete, risk_score | {red_flags, routing_decision, rule_fired, ruleset_version, flags}                                     | AML Specialist has completed, or an earlier step failed (fail-safe) |
| Narrative Generator    | routing_decision, red_flags, evidence_ref, flags                  | {justification, grounding_result, narrative_fallback, prompt_version, template_version, llm_model_id}            | routing_decision is set       |

**Fail-safe:** if any node fails or evidence is incomplete, the Orchestrator still runs routing and applies rule 2 (Medium, with the error reason in `flags`). A failure never becomes FP.

Each node's actual function signature (for the build spec, not just architecture doc) should look like:

```
async function dataResearcherNode(state: AlertState): Promise<Partial<AlertState>>
```

\- takes the full state (read-only), returns only the fields it's allowed to write. LangGraph merges the partial return into shared state under the Orchestrator's control.

## **1c. Routing & Checkpoints**

**Routing rules** (fixed, versioned configuration in Phase 1; first match wins):

1. Strong watchlist match, PEP, adverse media, or known laundering pattern → escalate
2. Incomplete evidence or any step failed → medium (error reason in `flags`)
3. Partial watchlist match → medium
4. risk_score above the high threshold → escalate
5. risk_score between the thresholds → medium
6. risk_score below the low threshold, no flags, complete evidence → fp (recommendation only)

Thresholds (example 0.3 / 0.7; match thresholds example 0.70 / 0.90) are set by the AML SME and versioned.

LangGraph checkpointing - what gets persisted, and when it's pruned:

- Checkpoints are stored in PostgreSQL and written after every node completes (not just at the end) - this is what makes crash recovery mid-run possible.

- On crash/restart, LangGraph resumes from the last completed node rather than re-running the whole alert from scratch - important since Data Researcher and enclave calls shouldn't be re-triggered unnecessarily.

- Checkpoints never contain raw PII or keys (covered by the automated PII scan).

Pruning: in Phase 1, checkpoints are deleted once the alert's decision record is saved, and all full-detail records are deleted after the 90-day retention window. In Phase 2, held/escalated alerts awaiting L2 action keep their checkpoint alive until resolved.

## **1d. Output Guardrails (Narrative Generator)**

**Templates:** three configurable, versioned templates — one per disposition (fp, medium, escalate) — each with alert-type sections. Common structure: alert summary; customer and account context; activity reviewed; findings and red flags; conclusion and rationale. Factual sections are filled by code from placeholders; the model writes findings and rationale only, using placeholders for every number, date and amount. The escalate template follows who / what / when / where / why / how. Templates are owned by the AML SME and Compliance; `template_version` is recorded on each decision.

JSON Schema the Narrative Generator's output must validate against before it's accepted:

```
{
"type": "object",
"required": ["narrative_text", "reason_codes", "evidence_refs"],
"properties": {
"narrative_text": { "type": "string", "minLength": 1 },
"reason_codes": {
"type": "array",
"items": { "enum": ["SANCTIONS_HIT", "SANCTIONS_PARTIAL_MATCH", "PEP_HIT", "ADVERSE_MEDIA", "STRUCTURING", "FAN_OUT", "FAN_IN", "CYCLE", "SCORE_HIGH", "SCORE_GRAY_ZONE", "LOW_RISK_NO_FLAGS", "EVIDENCE_INCOMPLETE", "SYSTEM_ERROR", "NO_PLAYBOOK"] }
},
"evidence_refs": { "type": "array", "items": { "type": "string" }, "minItems": 1 }
}
}
```

reason_codes enum enforces the earlier decision that codes come from a fixed, versioned vocabulary - not model-invented strings. Codes for partial matches, errors and missing playbooks are included so fail-safe outcomes are explained too.

**Grounding checks** (deterministic code, in order): (1) schema; (2) every placeholder exists in the evidence; (3) no stray numbers, dates or amounts outside an allow-list; (4) every evidence_ref points to a real evidence record; (5) reason codes from the approved list; (6) narrative agrees with score and disposition; (7) any watchlist mention matches the enclave result; (8) model sections reference at least one evidence item (no boilerplate).

**Prompt-injection controls:** source free text (memos, references, names) is passed only as delimited data, minimized and truncated; instruction-like content sets the `POSSIBLE_INJECTION` flag; the model has no tools and cannot change routing.

Retry/fallback logic:

- Grounding or schema validation fails, or the model errors - retry once with the validation error appended to the prompt context (tells the model exactly what was malformed).

- **Second failure -** do not halt: fill the same template from data fields only (without the model sections), set `narrative_fallback = true` and record the failed check number in `grounding_result`. The score and disposition are never affected; the alert still reaches the analyst with a readable, evidence-grounded narrative.

- This failure path is recorded in the step-level trace table in PostgreSQL (Phase 1; OpenTelemetry in Phase 2), since a narrative-generation failure is itself an event worth tracing for reliability monitoring.

# **2. Hexagonal Model Integration Layer (LLM Decoupling)**

## **2a. Port Definition - LLMModelPort**

The point of a hexagonal port is that every agent talks to one stable interface, never to a vendor SDK directly:

```
interface LLMModelPort {
invoke(request: ModelRequest): Promise<ModelResponse>;
}
interface ModelRequest {
system_context: string; // role/task framing - agent-specific, built by the calling node
structured_input: object; // the actual data payload (evidence, prior state, etc.)
output_schema: JSONSchema; // the schema the response MUST validate against (per 1d)
max_retries: number; // schema-validation retry budget (default: 1, per 1d fallback logic)
trace_id: string; // propagated for OpenTelemetry span correlation (ties to Section 3)
}
interface ModelResponse {
parsed_output: object; // schema-validated JSON, guaranteed to match output_schema
raw_completion: string; // unparsed text, retained for Langfuse trace only - never used downstream
token_usage: { input: number; output: number };
latency_ms: number;
model_version: string; // adapter-reported, e.g. "claude-sonnet-4-6" or "gpt-4o-2026-01"
validation_attempts: number; // 1 if passed on first try, 2 if retried once, etc.
}
```

The critical design rule: every field an agent needs to reason about (evidence, prior state, routing context) goes in through structured_input - never string-interpolated directly into a vendor-specific prompt template inside an adapter. The port, not the adapter, is where prompt construction logic lives.

## **2b. Adapter Specs**

Each adapter's only job: take a ModelRequest, translate it into that vendor's actual API call shape, and translate the response back into a ModelResponse. Nothing else.

**Azure OpenAI Adapter:**

```
class AzureOpenAIAdapter implements LLMModelPort {
async invoke(request: ModelRequest): Promise<ModelResponse> {
const azureRequest = {
messages: [
{ role: "system", content: request.system_context },
{ role: "user", content: JSON.stringify(request.structured_input) }
],
response_format: { type: "json_schema", json_schema: request.output_schema },
// Azure-specific: deployment name, API version - config-driven, not hardcoded
};
const response = await azureClient.chat.completions.create(azureRequest);
return this.toModelResponse(response, request.trace_id);
}
private toModelResponse(raw, traceId): ModelResponse { /* pure translation, no business logic */ }
}
```

**AWS Bedrock (Anthropic) Adapter:**

```
class BedrockAnthropicAdapter implements LLMModelPort {
async invoke(request: ModelRequest): Promise<ModelResponse> {
const bedrockRequest = {
modelId: config.bedrockModelId, // e.g. "anthropic.claude-sonnet-4-6-v1"
body: JSON.stringify({
messages: [{ role: "user", content: request.system_context + "\n" + JSON.stringify(request.structured_input) }],
// Bedrock/Anthropic-specific: tool-use forcing for schema conformance, not response_format
})
};
const response = await bedrockClient.invokeModel(bedrockRequest);
return this.toModelResponse(response, request.trace_id);
}
private toModelResponse(raw, traceId): ModelResponse { /* pure translation, no business logic */ }
}
```

**The guarantee, made concrete and testable - not just stated:**

- **No agent code ever imports azureClient or bedrockClient directly.** Only the two adapter files may import a vendor SDK. This should be an enforced lint rule (an architecture-fitness-function test that fails CI if any file outside /adapters/ imports a vendor SDK package), not a convention people are trusted to follow.

- **No adapter contains agent-specific reasoning.** An adapter doesn't know it's serving the Narrative Generator vs. the narration-sufficiency judge - it only sees a generic ModelRequest. A branch like 'if this is a narrative generation call, do X' belongs in the calling agent, not the adapter.

- **Swap test, as an actual CI check:** the same ModelRequest fixture run through both adapters should produce structurally valid ModelResponse objects - proving swap-safety isn't just a design claim, it's something automated tests verify on every change.

## **2c. Adapter Selection & Runtime Behavior**

```
const adapter: LLMModelPort = config.llm_provider === "azure_openai"
? new AzureOpenAIAdapter()
: new BedrockAnthropicAdapter();
```

Single config value (env var or BRE-style config, per Section 5's pattern) determines which adapter is live. Swapping providers is a config change plus a deploy - not a code change to any agent.

**Phase 1:** a sandbox adapter (or stub) runs on synthetic / de-identified data until private VPC hosting and a zero-retention DPA are confirmed; the production adapter is then switched in by configuration. The LLM model version is pinned and recorded as `llm_model_id` (temperature 0 recommended; pending confirmation).

**Failure handling worth specifying now, since it wasn't in the source directive but is a real gap:**

- **Vendor outage / rate limit:** the port should support an optional fallback adapter (secondary vendor) - this is actually the strongest argument for building this layer at all, not just vendor-cost flexibility but availability.

- **Retry-then-fail path (from 1d) lives at the agent level, not the adapter level -** the adapter just reports success/failure of a single call; the retry-once-then-template-fallback logic (§1d) belongs in the calling node, since that's business logic, not vendor translation.

## **2d. What This Closes From Earlier Open Items**

This is the actual implementation of the commitment made in the C-suite prep: model integration is loosely coupled - swapping providers means swapping the adapter, not touching orchestration, agent logic, or prompt handling. It also directly answers the CISO's 'which endpoint' question structurally - regardless of which vendor is finally selected, the adapter for it already has a defined shape here, so building it isn't blocked on that decision being finalized.

# **3. Infrastructure, Event Streaming & Telemetry**

*Phase 1 scope: PostgreSQL only (records, evidence, screening results, narratives, step-level traces, batch runs), 90-day retention. Kafka, OpenTelemetry and Glacier tiering below are Phase 2; pgvector is Phase 3.*

## **3a. Persistence — PostgreSQL (Phase 1)**

All tables live in the agent's own PostgreSQL. The bank's alert table (loaded by the existing process) is **read only** and never updated. Encrypted identity is stored as ciphertext with a KMS key reference; keys never live in the database.

**Retention and immutability:** full-detail records are kept 90 days. Decision records are append-only: the application can insert but not update or delete them (database permissions); a re-run creates a new record linked to the original. **Long-term:** a compact, append-only decision record is kept in `decision_records_compact` for the period set by Compliance (5–7 years), excluded from the 90-day purge (PM Context §2; ADR-002)

### **alerts — one row per alert picked up**

**Purpose:** the anchor every other table references back to.

```sql
CREATE TABLE alerts (
  alert_id UUID PRIMARY KEY,
  batch_id VARCHAR(32) NOT NULL,                 -- e.g. 2026-10
  alert_type VARCHAR(40) NOT NULL,               -- selects the evidence playbook
  customer_link_token VARCHAR(128) NOT NULL,     -- HMAC of customer ID: same for every alert of a customer, used to link and join
  encrypted_customer_id BYTEA NOT NULL,          -- ciphertext, decryptable only by the re-link service
  key_id VARCHAR(128) NOT NULL,                  -- reference to the KMS key used above; never the key itself
  trace_id VARCHAR(64) NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_alerts_batch ON alerts(batch_id);
CREATE INDEX idx_alerts_link_token ON alerts(customer_link_token);
CREATE INDEX idx_alerts_trace_id ON alerts(trace_id);
```

### **alert_processing_status — batch control table**

**Purpose:** tracks where each alert is in the batch job (not the AML outcome), so alerts are processed once, late arrivals are picked up next run, and a failed run resumes where it stopped.

```sql
CREATE TABLE alert_processing_status (
  alert_id UUID PRIMARY KEY,                     -- source alert ID; unique, so an alert is processed once
  batch_id VARCHAR(32) NOT NULL,
  status VARCHAR(20) NOT NULL CHECK (status IN ('new','in_progress','completed','error','rejected')),
  reason TEXT,                                   -- error or rejection reason
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

### **batch_runs — one row per monthly run**

**Purpose:** proves completeness: alerts picked up = completed + error + rejected.

```sql
CREATE TABLE batch_runs (
  run_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  batch_id VARCHAR(32) NOT NULL,
  started_at TIMESTAMPTZ NOT NULL,
  finished_at TIMESTAMPTZ,
  picked_up INT NOT NULL DEFAULT 0,
  completed INT NOT NULL DEFAULT 0,
  errored INT NOT NULL DEFAULT 0,
  rejected INT NOT NULL DEFAULT 0,
  counts_by_disposition JSONB,                   -- fp / medium / escalate
  reconciled BOOLEAN NOT NULL DEFAULT false
);
```

### **agent_status_log — step-level trace (Phase 1 replacement for OpenTelemetry)**

**Purpose:** answers "which step is this alert at, and what happened at each step" — timing, LLM calls and errors per node, linked by trace_id.

```sql
CREATE TABLE agent_status_log (
  log_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  alert_id UUID NOT NULL REFERENCES alerts(alert_id),
  trace_id VARCHAR(64) NOT NULL,
  agent_name VARCHAR(40) NOT NULL,
  step VARCHAR(60) NOT NULL,                     -- e.g. playbook_step, enclave_call, scoring_call, llm_port_invoke
  status VARCHAR(20) NOT NULL,                   -- started / succeeded / failed / retried
  duration_ms INT,
  detail JSONB,                                  -- error reason, token usage, model version; never raw PII
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_status_log_trace ON agent_status_log(trace_id);
```

### **alert_decisions — the outcome record**

**Purpose:** what the system recommended, the rule that decided it, and every version used.

```sql
CREATE TABLE alert_decisions (
  decision_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  alert_id UUID NOT NULL REFERENCES alerts(alert_id),
  supersedes_decision_id UUID REFERENCES alert_decisions(decision_id),   -- set on a deliberate re-run
  risk_score NUMERIC(5,4) CHECK (risk_score BETWEEN 0 AND 1),           -- null if scoring failed (fail-safe)
  pattern_signals JSONB,
  red_flags TEXT[] NOT NULL DEFAULT '{}',
  routing_decision VARCHAR(20) NOT NULL CHECK (routing_decision IN ('fp','medium','escalate')),
  rule_fired VARCHAR(40) NOT NULL,
  flags TEXT[] NOT NULL DEFAULT '{}',            -- SYSTEM_ERROR:<reason>, NO_PLAYBOOK, POSSIBLE_INJECTION
  evidence_hash VARCHAR(128),
  scorer_version VARCHAR(64) NOT NULL,
  ruleset_version VARCHAR(64) NOT NULL REFERENCES bre_rule_versions(rule_id),
  playbook_version VARCHAR(64),
  prompt_version VARCHAR(64),
  template_version VARCHAR(64),
  llm_model_id VARCHAR(64),
  watchlist_snapshot_date DATE,
  pipeline_version VARCHAR(64) NOT NULL,
  record_hash VARCHAR(128) NOT NULL,             -- hash of this row's contents: any later change is detectable
  decided_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
-- Application role: INSERT and SELECT only (append-only).
```

### **alert_evidence — what was gathered, with its fingerprint**

**Purpose:** records the evidence used and its hash. Evidence content is stored for the 90-day window so the hash can be recalculated and checked.

```sql
CREATE TABLE alert_evidence (
  evidence_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  alert_id UUID NOT NULL REFERENCES alerts(alert_id),
  playbook_version VARCHAR(64) NOT NULL,
  evidence_type VARCHAR(40) NOT NULL,
  evidence_ref VARCHAR(255) NOT NULL,            -- source reference
  evidence_payload JSONB,                        -- evidence as used, PII fields masked; deleted after 90 days
  evidence_hash VARCHAR(128) NOT NULL,           -- hash of the payload, saved at decision time
  complete BOOLEAN NOT NULL,
  retrieved_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

### **screening_results — Secure Enclave output**

**Purpose:** one row per potential watchlist match, with list version for audit. No raw PII: list-side details and match metadata only.

```sql
CREATE TABLE screening_results (
  screening_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  alert_id UUID NOT NULL REFERENCES alerts(alert_id),
  status VARCHAR(20) NOT NULL CHECK (status IN ('completed','failed')),
  match_score NUMERIC(5,4),
  match_type VARCHAR(20) CHECK (match_type IN ('exact','fuzzy','alias','transliteration')),
  list_name VARCHAR(40),                         -- OFAC_SDN, UN, EU, UK_HMT, PEP, ADVERSE_MEDIA
  list_entry_id VARCHAR(64),
  list_version VARCHAR(32),                      -- list publication date
  matched_fields TEXT[],
  screened_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

### **justifications — the Narrative Generator's structured output**

**Purpose:** stores the plain-English explanation, its supporting structure and the grounding result.

```sql
CREATE TABLE justifications (
  justification_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  alert_id UUID NOT NULL REFERENCES alerts(alert_id),
  narrative_text TEXT NOT NULL,
  reason_codes TEXT[] NOT NULL,
  evidence_refs TEXT[] NOT NULL,
  template_version VARCHAR(64) NOT NULL,
  grounding_passed BOOLEAN NOT NULL,
  failed_check INT,
  narrative_fallback BOOLEAN NOT NULL DEFAULT false,
  trace_id VARCHAR(64) NOT NULL
);
```

### **pii_reveal_log — identity reveals by analysts**

**Purpose:** every time the re-link service reveals a customer's identity to an analyst.

```sql
CREATE TABLE pii_reveal_log (
  reveal_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  alert_id UUID NOT NULL REFERENCES alerts(alert_id),
  analyst_id VARCHAR(64) NOT NULL,
  analyst_role VARCHAR(10) NOT NULL CHECK (analyst_role IN ('L1','L2')),
  reason TEXT NOT NULL,
  revealed_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

### **review_actions — human decisions (Phase 2)**

**Purpose:** records what a human reviewer actually did, layered on top of the automated recommendation. Not built in Phase 1 (no analyst action model); a simple analyst decision log is an open item (PM Context §2).

```sql
CREATE TABLE review_actions (
  review_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  alert_id UUID NOT NULL REFERENCES alerts(alert_id),
  reviewer_id VARCHAR(64) NOT NULL,
  action VARCHAR(30) NOT NULL,
  review_status VARCHAR(20) NOT NULL,
  corrected_evidence_ref VARCHAR(255),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

### **bre_rule_versions — the rule and threshold audit trail**

**Purpose:** every version of every threshold/typology rule ever active, so any historical decision can be tied back to the exact rule that produced it. In Phase 1 rows are written from the versioned configuration, approved by the AML SME; the editable BRE API (§5b) is Phase 2.

```sql
CREATE TABLE bre_rule_versions (
  rule_id VARCHAR(64) PRIMARY KEY,
  definition JSONB NOT NULL,
  effective_from TIMESTAMPTZ NOT NULL,
  changed_by VARCHAR(64) NOT NULL,
  approved_by VARCHAR(64) NOT NULL
);
```

## **3b. pgvector — Phase 3 (not built in Phase 1 or 2)**

*Semantic typology similarity is out of scope until Phase 3. The design below is kept for reference only.*

CREATE EXTENSION IF NOT EXISTS vector;

This line loads the pgvector extension into PostgreSQL, enabling a native VECTOR column type and similarity-search operators — it's what lets a single Postgres instance handle semantic lookups without a separate vector database service, per the doc's stated design choice.

### **typology_embeddings — semantic pattern matching**

**Purpose:** stores a vector representation of each known laundering typology, so the system can later compare a new alert's pattern against known typologies by similarity, not just exact rule matches. Per the roadmap, this feeds **Phase 3's**semantic typology-similarity research — strictly advisory, never writing to red_flags or influencing routing.

sql

CREATE TABLE typology_embeddings (

id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

typology_name VARCHAR(64) NOT NULL,

embedding VECTOR(1536) NOT NULL,

metadata JSONB

);

- **id** — own key; there can be multiple embeddings per typology over time (e.g., if the embedding model changes and typologies get re-embedded), so this isn't keyed directly on typology_name.

- **typology_name** — the human-readable typology this vector represents (e.g., 'structuring', 'fan_out') — lets you go from a similarity match back to a name a compliance officer recognizes.

- **embedding** — the actual vector, VECTOR(1536) meaning a 1,536-dimensional embedding (a common size for many embedding models — the exact number should match whichever embedding model is finally selected, so treat 1536 as a placeholder pending that decision).

- **metadata** — flexible JSONB for anything else worth attaching (which embedding model/version produced this vector, when it was generated, source description) — kept flexible since embedding metadata needs tend to grow over time and shouldn't require schema migrations each time.

### **narrative_precedents — retrieval grounding for the Narrative Generator**

**Purpose:** lets the Narrative Generator optionally retrieve similar past justifications for **style grounding only** — per the Architecture doc's explicit caveat that this is scoped for consistency of writing style, not for pulling facts into a new narrative (which would risk the evidence-grounding guarantee from Section 1d).

sql

CREATE TABLE narrative_precedents (

id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

alert_id UUID REFERENCES alerts(alert_id),

embedding VECTOR(1536) NOT NULL,

narrative_text TEXT NOT NULL,

created_at TIMESTAMPTZ NOT NULL DEFAULT now()

);

- **alert_id** — which alert this precedent narrative originally belonged to — nullable-by-reference (REFERENCESwithout NOT NULL) since a precedent might outlive the alert's own retention window in alerts, depending on how the tiered storage policy interacts with this table (worth deciding explicitly later — should precedents get pruned when their source alert ages out, or kept independently as a style corpus?).

- **embedding** — vector representation of the narrative text, used to find "narratives similar in style/structure to what I'm about to write."

- **narrative_text** — the actual past justification text being retrieved for style reference.

- **created_at** — when this precedent was captured, useful if you want to bias retrieval toward more recent narratives (writing style/terminology conventions can drift over time).

### **HNSW Indexes — making similarity search fast**

sql

CREATE INDEX idx_typology_embedding_hnsw ON typology_embeddings

USING hnsw (embedding vector_cosine_ops)

WITH (m = 16, ef_construction = 64);

CREATE INDEX idx_precedent_embedding_hnsw ON narrative_precedents

USING hnsw (embedding vector_cosine_ops)

WITH (m = 16, ef_construction = 64);

SET hnsw.ef_search = 40;

- **HNSW** (Hierarchical Navigable Small World) — an approximate-nearest-neighbor index type. Without it, a similarity search would have to compare the query vector against *every* row (a full scan) — fine at a handful of rows, unworkable once you have thousands of embeddings. HNSW trades a small amount of accuracy for a large speed gain.

- **vector_cosine_ops** — tells the index to measure similarity using cosine distance (the angle between vectors) rather than Euclidean distance — cosine is the standard choice for text-embedding similarity, since it's insensitive to vector magnitude and focuses purely on directional similarity in meaning.

- **m = 16** — controls how many connections each node in the index graph maintains. Higher m means better recall but more memory and slower index builds; 16 is a reasonable middle ground at the scale this system operates at (thousands, not billions, of vectors).

- **ef_construction = 64** — controls how thorough the index-building search is when the index is first created; higher values build a more accurate index at the cost of longer build time. 64 is a standard starting point.

- **SET hnsw.ef_search = 40** — a **query-time** setting (not baked into the index itself), controlling how many candidates are examined per search — the recall/speed tradeoff at *query* time rather than build time. This can be tuned per-session without rebuilding the index, so it's a good first lever to adjust if search quality needs improving later.

**Worth flagging explicitly:** these defaults (m=16, ef_construction=64, ef_search=40) are reasonable starting points, not benchmarked values — they should be revisited once there's a real sense of how many typology embeddings and narrative precedents actually accumulate in production, since HNSW tuning is workload-dependent.

## **3c. Phase 1 alert intake — monthly batch job**

There is no Kafka in Phase 1. Alerts arrive monthly and are loaded into the bank's alert table by the existing process. A new monthly batch job:

1. Starts after the existing load signals completion.
2. Picks up every alert in the alert table without a `completed` status in `alert_processing_status` (status-based, not date-based, so late arrivals are picked up next run).
3. Validates required fields; invalid records are marked `rejected` with a reason and reported.
4. Runs the full LangGraph pipeline per alert, in parallel up to a fixed limit; each alert is processed once (alert_id is the unique key; one run at a time).
5. Resumes after a failure from the control table (completed alerts skipped, in-progress alerts retried).
6. Reconciles at the end: picked up = completed + error + rejected, recorded in `batch_runs`, with a run summary sent to the support team.

*Items 1 and 3–6 are proposed safeguards pending confirmation (PM Context §2).* Alerts whose processing fails are not lost: they are dispositioned Medium with the error reason (fail-safe) and appear in the analyst queue.

## **3d. Event streaming (Kafka) — Phase 2+, only if alert frequency increases**

*Kept for reference. In Phase 1 the batch job above replaces these topics; the DLQ role is covered by the fail-safe (Medium with error reason) and the `error` status in the control table.*

- **Streaming (Kafka):** Map the event topology - topic names, consumer groups, partitioning strategies for horizontal scaling, and Dead-Letter Queue (DLQ) exception handling.

### **Topic 1: alerts.incoming**

**Purpose:** the entry point — every new alert lands here before a LangGraph pipeline run picks it up.

| **Setting**    | **Value**            | **Why**                                                                                                                                                                                                                                                                                                                  |
|----------------|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Partition key  | alert_id             | Ensures alerts are spread evenly across partitions. Partitioning by something like customer_id instead would risk a "hot partition" — one customer generating a burst of alerts would pile onto a single partition while others sit idle. alert_id guarantees even distribution since it's effectively random per alert. |
| Consumer group | orchestrator-workers | A horizontally scaled pool — each worker instance picks up an alert, runs the *full* LangGraph pipeline for it (Data Researcher → AML Specialist → routing → Narrative Generator), start to finish, before picking up the next.                                                                                          |

### **Topic 2: alerts.dlq (Dead-Letter Queue)**

**Purpose:** catches alerts that failed processing after exhausting their retry budget — the safety net so a broken alert doesn't silently vanish or get stuck retrying forever.

| **Setting**    | **Value**   | **Why**                                                                                                                                    |
|----------------|-------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Partition key  | alert_id    | Same rationale as above — even distribution, and keeps all failure-related messages for one alert together if there happen to be multiple. |
| Consumer group | dlq-monitor | A separate, dedicated consumer whose job is purely to surface failures to humans — it doesn't do any AML processing itself.                |

**What triggers a message landing here:** if the enclave call or a data source errors out repeatedly, the alert is routed here rather than left in limbo. (A narrative failure does not land here: per §1d it falls back to the template.)

**What happens to the alert itself:** it is dispositioned Medium with the error reason (fail-safe), so it surfaces directly in the L1 UI as something needing human attention — never silently dropped and never FP.

### **Topic 3: alerts.completed**

**Purpose:** finalized outcomes ready for delivery — the last stop before an alert's disposition and justification reach the outside world.

| **Setting**    | **Value**        | **Why**                                                                                                                                                                                                                                                                   |
|----------------|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Partition key  | alert_id         | Consistent with the other topics — same even-distribution rationale.                                                                                                                                                                                                      |
| Consumer group | delivery-workers | A separate pool whose only job is pushing the finished result to the secure dashboard or Case Management API — decoupled from the processing workers, so a slow or temporarily unavailable downstream delivery target doesn't back up the actual AML processing pipeline. |

**Why this is a separate topic rather than delivering directly from the Orchestrator:** decoupling processing from delivery means if the Case Management API has downtime, alerts keep processing normally and simply queue up here waiting for delivery to resume — rather than the whole pipeline stalling because the very last step can't complete.

## **3e. Telemetry & tiered storage — Phase 2**

*Phase 1 records the same steps in the `agent_status_log` table in PostgreSQL, linked by trace_id, and keeps full detail for 90 days. The span hierarchy and Glacier policy below are the Phase 2 design.*

- **Telemetry & Tiered Storage:** Map OpenTelemetry span hierarchies across all agent hops and API calls. Define the automated lifecycle policy moving records from 90-day hot storage to 7-year immutable S3 Glacier cold storage (Object Lock).

### **Corrected span hierarchy**

\[root span: alert_run\] trace_id = alert's trace_id ← this root IS the Orchestrator's own run

├─ span: orchestrator_dispatch (data_researcher)

│ └─ span: data_researcher_node

│ ├─ span: api_gateway_call (transaction history)

│ ├─ span: api_gateway_call (account profile)

│ ├─ span: api_gateway_call (prior alert context)

│ └─ span: enclave_screening_call

│

├─ span: orchestrator_dispatch (aml_specialist)

│ └─ span: aml_specialist_node

│ └─ span: scoring_endpoint_call

│

├─ span: orchestrator_routing ← no dispatch wrapper; this runs inside the Orchestrator itself, not a separate agent

│

├─ span: orchestrator_dispatch (narrative_generator)

│ └─ span: narrative_generator_node

│ └─ span: llm_port_invoke

│

└─ span: delivery

### **The policy, as logic**

Nightly batch job, evaluating every trace older than 90 days:

IF the alert's routing_decision was 'escalate' OR 'medium'

OR alert.trace_id IN audit_sample_set:

→ retain full trace in hot storage (no action taken)

ELSE:

→ extract compact decision record:

(evidence_refs, evidence_hash, risk_score, ruleset_version and all other versions, red_flags, routing_decision, rule_fired, narrative, record_hash)

→ write compact record to S3 Glacier (Object Lock: COMPLIANCE mode, 7-year retention)

→ delete full trace from hot storage

*Phase 1 note:* resolved 2026-11-17 — from Phase 1 onward the compact decision record above is kept in PostgreSQL, append-only, for the period set by Compliance (5–7 years). Glacier tiering remains Phase 2 (PM Context §2; ADR-002).

# **4. Shadow-Mode Pipeline & MLOps (MRM Readiness)**

*Phase 2. Phase 1 uses a placeholder scorer and no shadow pipeline. The shadow pipeline below assumes Kafka; with the monthly batch, the same isolation is achieved by a separate shadow job reading the batch's stored evidence and writing only to `shadow_evaluations`. MRM engagement and the validation methodology (§ Drift & Validation) apply before automatic closure.*

- **Shadow Pipeline:** Design the read-only Kafka consumer setup that runs parallel evaluation over live alerts without writing to production case management systems.

### **Design: read-only Kafka consumer, isolated from production writes**

alerts.incoming (existing topic, per 3c)

│

├──► orchestrator-workers (existing consumer group — production pipeline, unchanged)

│

└──► shadow-evaluation-workers (NEW consumer group — read-only shadow pipeline)

**Key design decision: shadow evaluation is a separate consumer group on the *same* topic**, not a copy of the data pushed somewhere else. Kafka consumer groups are independent by design — adding a new consumer group to alerts.incoming doesn't affect the existing orchestrator-workers group at all; both simply read the same stream independently, at their own pace. This is what makes "parallel evaluation without touching production" true at the infrastructure level, not just a policy promise.

#### **Shadow pipeline flow**

shadow-evaluation-workers consumes alert from alerts.incoming

│

▼

Re-run Data Researcher's evidence-gathering result (read from alert_evidence, per 3a —

NOT a new live API call; re-uses the evidence the production run already gathered,

so the shadow model is scored on identical input to the live model)

│

▼

Candidate model scores the evidence → shadow_risk_score, shadow_pattern_signals

│

▼

Write to shadow_evaluations table (NEW — isolated from alert_decisions entirely)

│

▼

(No further action. No routing. No write to AlertState. No delivery. Ends here.)

### **New table: shadow_evaluations**

sql

CREATE TABLE shadow_evaluations (

shadow_eval_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

alert_id UUID NOT NULL REFERENCES alerts(alert_id),

candidate_model_version VARCHAR(64) NOT NULL,

shadow_risk_score NUMERIC(5,4) NOT NULL CHECK (shadow_risk_score BETWEEN 0 AND 1),

shadow_pattern_signals JSONB NOT NULL,

shadow_routing_decision VARCHAR(20) NOT NULL CHECK (shadow_routing_decision IN ('fp','medium','escalate')),

evaluated_at TIMESTAMPTZ NOT NULL DEFAULT now()

);

CREATE INDEX idx_shadow_eval_alert ON shadow_evaluations(alert_id);

CREATE INDEX idx_shadow_eval_model_version ON shadow_evaluations(candidate_model_version);

- **Drift & Validation Framework:** Define Population Stability Index (PSI) monitoring metrics. Document the dual-track validation methodology: SME stratified sampling protocol as Primary, with Statistical Power Analysis as the MRM fallback contingency.

Population Stability Index (PSI)

PSI = Σ \[ (Actual% - Expected%) × ln(Actual% / Expected%) \]

**Standard interpretation thresholds** (industry-common, worth adopting as the starting point):

| **PSI value** | **Interpretation**                                                        |
|---------------|---------------------------------------------------------------------------|
| \< 0.1        | No significant shift — no action needed                                   |
| 0.1 – 0.25    | Moderate shift — investigate, increase monitoring frequency               |
| \> 0.25       | Significant shift — triggers formal drift review, potential re-validation |

### **New table: model_drift_metrics**

sql

CREATE TABLE model_drift_metrics (

metric_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

model_version VARCHAR(64) NOT NULL,

measurement_period_start TIMESTAMPTZ NOT NULL,

measurement_period_end TIMESTAMPTZ NOT NULL,

psi_score NUMERIC(6,4) NOT NULL,

baseline_period_ref VARCHAR(64) NOT NULL, -- which validation period this PSI was measured against

bucket_distribution JSONB NOT NULL, -- the actual bucketed distributions, for audit/replay

flagged BOOLEAN NOT NULL DEFAULT false,

computed_at TIMESTAMPTZ NOT NULL DEFAULT now()

);

CREATE INDEX idx_drift_model_version ON model_drift_metrics(model_version);

CREATE INDEX idx_drift_flagged ON model_drift_metrics(flagged) WHERE flagged = true;

**bucket_distribution** stored as JSONB rather than just the final PSI number — this is deliberate: if a regulator or MRM reviewer asks "show me exactly how this PSI was calculated," you need the underlying bucket-by-bucket data, not just the summary statistic. Storing only the final number would make the calculation unauditable after the fact.

**flagged** — set true when PSI crosses the 0.25 significant-shift threshold, with a partial index (WHERE flagged = true) so querying "show me all currently-flagged drift events" stays fast even as this table grows.

# **5. Security, Enclave & BRE Configuration**

*Updated 2026-10-31 for the accepted tokenization and re-linking mitigations.*

- **Secure Enclave Spec:** Document the isolated subnet boundary, TLS transport encryption, and ephemeral memory sanitization protocol for the raw PII watchlist screening step.

- **BRE Data Model:** Define the JSON schema and API contract allowing compliance officers to update risk thresholds and typology parameters without an application release.

#### **Isolated subnet boundary**

VPC: typology-ai-core-vpc

│

├─ Public subnet (NAT gateway only — no application workloads here)

│

├─ Application subnet (private)

│ └─ Orchestrator, specialist agents, API gateway client

│

└─ Enclave subnet (private, further isolated)

└─ Enclave screening service ONLY

Security group: enclave-sg

\- Inbound: ONLY from application-subnet-sg, on the enclave's designated port; the request carries
the customer ID only — never raw identity

\- Outbound: ONLY (a) a dedicated read-only route to the customer system, used by the enclave to
fetch name, date of birth and address itself, and (b) KMS (encrypt and HMAC operations only)

\- Watchlists: Phase 1 uses free public sanctions files (OFAC SDN, UN Consolidated, EU, UK HMT)
loaded into the enclave before each monthly batch, plus AML SME test entries for PEP and adverse
media. File refresh runs on a controlled schedule; there is no live call to a paid provider in Phase 1

\- No route to the internet gateway

\- No route to the Postgres subnet directly (enclave never writes to the database —

it returns its result to the Data Researcher Agent, which writes the tokenized

outcome; the enclave itself has zero persistence responsibility)

#### **Ephemeral memory sanitization protocol**

This is the piece that makes "raw PII never leaves the enclave" true not just for data in transit, but for **data at rest in memory** during processing:

1\. Customer ID received; enclave fetches raw identity into process memory (for the single screening operation)

2\. Screening executed (sanctions/PEP/adverse media check)

3\. Result computed: customer_link_token (HMAC) + encrypted_customer_id + key_id, and for each
potential match: match_score, match_type, list_name, list_entry_id, list_version.
Screening failure returns status 'failed' (routed to Medium), never 'no match'

4\. Immediately upon returning the result:

\- Explicit memory zeroing of the buffer(s) holding raw PII

(not relying on garbage collection / process exit alone —

GC timing is non-deterministic and leaves a window where raw PII

sits in memory longer than necessary)

\- Process-level: use a language/runtime that supports secure memory

wiping primitives, or run the screening step in a short-lived,

single-purpose container that is destroyed (not just terminated —

destroyed, so its memory pages are reclaimed and not reused

without being cleared) immediately after each screening call

5\. No raw PII written to disk, swap, or any log at any point in this sequence

#### **Key management and identity reveal**

- **Keys never leave KMS.** No encryption or decryption key appears in AlertState, checkpoints, the database or logs; rows carry only `key_id`.
- **KMS permissions by role, enforced in the KMS key policy:** enclave — encrypt and HMAC only; re-link service — decrypt only; agents, LLM, batch job and logging — no KMS access.
- **Re-link service:** the only path from token back to identity. Role-based access for L1 and L2 analysts in the review screen, on demand, one alert at a time; never callable by AI components. Every reveal is written to `pii_reveal_log` (§3a); unusual reveal volume per analyst is reviewed.
- **PII inside evidence:** counterparty and beneficiary names, account numbers and memo content are masked or tokenized by the Data Researcher before evidence is stored or passed on (field list defined by the AML SME and Security — open item).
- **Key lifecycle (P2):** rotation period defined; older rows remain decryptable through `key_id` during retention; keys or records destroyed after retention.
- **Verification (M4 exit check):** zero raw PII outside the enclave (automated scan of PostgreSQL, checkpoints, traces and LLM inputs); an agent's decrypt attempt is denied; each reveal produces a log entry; the same customer always gets the same linking token.

### **5b. BRE Data Model**

**Scope clarification worth stating explicitly before the schema:** this is the **Phase 2** editable BRE — compliance-officer-facing, API-driven, versioned. It's distinct from Phase 1's fixed-config thresholds living directly in the Orchestrator (our earlier decision). This table and API only make sense once the system has moved past Phase 1's "simple, fixed values" stage — worth keeping that phase boundary explicit in whatever document this lands in, so it doesn't get read as contradicting the Phase 1 simplification.

#### **JSON Schema for a BRE rule definition**

json

{

"type": "object",

"required": \["rule_type", "parameters", "effective_from"\],

"properties": {

"rule_type": {

"enum": \["routing_threshold", "pattern_threshold"\]

},

"parameters": {

"type": "object",

"oneOf": \[

{

"description": "routing_threshold parameters",

"properties": {

"low_threshold": { "type": "number", "minimum": 0, "maximum": 1 },

"high_threshold": { "type": "number", "minimum": 0, "maximum": 1 }

},

"required": \["low_threshold", "high_threshold"\]

},

{

"description": "pattern_threshold parameters",

"properties": {

"typology": { "enum": \["fan_out", "fan_in", "cycle", "structuring"\] },

"threshold_value": { "type": "number" },

"comparison": { "enum": \["greater_than", "equal_to", "less_than"\] }

},

"required": \["typology", "threshold_value", "comparison"\]

}

\]

},

"effective_from": { "type": "string", "format": "date-time" },

"changed_by": { "type": "string" }

}

}

- **rule_type as an enum** distinguishing routing_threshold from pattern_threshold — mirrors the two rule categories the Orchestrator applies (per our BRE consolidation: routing thresholds on score, pattern thresholds on signals) — this schema is the editable-config version of exactly that split.

- **oneOf on parameters** — enforces that a routing-threshold rule and a pattern-threshold rule have structurally different, type-checked shapes, rather than one loose object where a compliance officer could accidentally submit a malformed or category-mismatched rule.

- **low_threshold/high_threshold bounded 0–1** — schema-level validation preventing an invalid rule (e.g., a threshold above 1) from ever being submitted, not just relying on application code to catch it.

#### **API contract**

POST /bre/rules

Body: { rule_type, parameters, effective_from }

Auth: compliance_officer role required (RBAC-enforced, not just app-layer convention)

Effect:

1\. Validate against the JSON Schema above

2\. Write new row to bre_rule_versions (per Section 3a) — NEVER updates an existing row;

every change is a new version, preserving full history

3\. rule_id auto-generated as {rule_type}\_{typology_or_scope}\_v{n}

4\. changed_by populated from the authenticated compliance officer's identity

Response: { rule_id, effective_from, status: "scheduled" \| "active" }

GET /bre/rules/active

Returns: the currently active rule set (the version with the latest effective_from

that is \<= now()) — this is what the Orchestrator's routing logic actually queries

at decision time

GET /bre/rules/{rule_id}

Returns: full historical detail on a specific rule version — for audit lookups

tracing which threshold_version (per alert_decisions, Section 3a) produced a

specific historical decision

**Why every change is a new version, never an in-place update:** this is the mechanism that makes "every rule change is itself versioned and logged for audit" (from the Architecture doc) actually true. An in-place update would destroy the historical record of what the threshold *used to be* — which breaks the ability to answer "what rule was active when this alert was decided six months ago," a question alert_decisions.threshold_version (Section 3a) is specifically designed to answer via foreign key.
