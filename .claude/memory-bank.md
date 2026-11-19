# Memory Bank — Typology AI Core

Distilled, stable facts for any agent working in this repo. This is a fast-path
summary, not the source of truth — for anything not covered here, or if something
here looks out of date, check `docs/typology_core/pm/16_PM-Context.md` (the
designated source of truth) and update this file to match.

**Never record golden-data labels (guardrail #6, no ground-truth leakage) or real
customer/PII data (guardrail #4) here — synthetic/de-identified references only.**

## What this system is

Typology AI Core automates first-level (L1) AML alert triage: gather evidence
via fixed playbooks, screen watchlists inside a Secure Enclave, score risk, and
assign a disposition (False Positive / Medium / Escalate) through deterministic
rules — never model judgment. **Phase 1 is recommendation-only: nothing is
closed, every alert goes to an analyst.** Auto-close comes later, after months
of validation and Model Risk Management (MRM) sign-off.

## Non-negotiable guardrails

1. The AI never makes the final call — fixed rules turn a score into a
   disposition; Phase 1 disposition is always a recommendation.
2. Any red flag forces escalation, regardless of score.
3. Failures never become False Positives — they go to Medium with the error reason.
4. No raw PII outside the Secure Enclave; keys never leave KMS; every identity
   reveal is logged.
5. Read-only, non-destructive — never writes to, updates, or deletes source-system data.
6. No ground-truth leakage — evaluation labels are never shown to the system at decision time.
7. The LLM never supplies facts — narrative numbers/dates/amounts come from evidence via placeholders.

## Phase 1 architecture decisions already resolved

- **Orchestration:** LangGraph, stateful, with PostgreSQL checkpoints.
- **Storage:** PostgreSQL only (decision records, evidence, traces, batch summaries); 90-day retention. No Kafka, no Langfuse/OpenTelemetry, no pgvector in Phase 1.
- **LLM access:** behind a "model port" (hexagonal boundary) — never call a vendor SDK directly, so swapping providers only touches the adapter. Phase 1 uses a sandbox/stub endpoint on synthetic data.
- **Scoring:** placeholder scorer (simple weighted formula) — no trained model yet.
- **Ingestion:** no event streaming; a monthly batch job picks up alerts already loaded by an existing process.
- **PII:** Secure Enclave pattern — raw PII only inside the enclave for the length of a screening check; HMAC linking token + encrypted ID leave it, never raw identity.
- **Routing:** two AML-SME-set thresholds, six-rule first-match-wins order (red flag > evidence failure > partial match > score band).

## The AI SDLC (how work gets built here)

8 stages, each with a gate: **1** Development Specification (G0 entry, G1) →
**2** Session/WBS Planning (G2) → **3** Agentic Development: PLAN → CONCUR →
ACT → VERIFY → COMMIT → EVIDENCE (G3 per session) → **4** AI-Specific
Evaluation (G4) → **5** Independent AI Audit (G5) → **6** Development Quality
Gate (G6) → **7** Sprint Retrospective (G7) → **8** Handshake (G8).

Key rules: golden/audit data is prepared and specs are written *before* the
coding agent sees the implementation; the coding agent can read but never
change golden data; on gate failure, work returns to the stage where the fault
started, not just the current stage.

Full process: `docs/typology_core/06_AI_SDLC_Development_Build_Phase.md` and
`docs/typology_core/07_stage_gates_and_remediation.md`.

## Where to look for more

| Need | Doc |
|---|---|
| Shared facts, open decisions, architecture log | `docs/typology_core/pm/16_PM-Context.md` |
| Guardrails, KPIs, vision | `docs/typology_core/pm/01_Project-Charter.md` |
| Build steps, milestones M0–M5 | `docs/typology_core/code_builder/03_MVP-build.md` |
| The SDLC process itself | `docs/typology_core/06_AI_SDLC_Development_Build_Phase.md` |
