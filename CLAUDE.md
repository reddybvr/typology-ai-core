# CLAUDE.md — Typology AI Core
**Version:** 0.4  **Last updated:** 2027-01-01  **Owner:** Engineering Lead

## 1. What this repository is
Typology AI Core is an agentic AI system that automates first-level (L1) AML alert research: gathering evidence through fixed playbooks, screening watchlists inside a Secure Enclave, scoring risk, and assigning every alert a disposition (False Positive, Medium, or Escalate) through fixed, versioned rules — never model judgment.
Phase 1 builds this pipeline on the monthly alert batch with a placeholder scorer and **recommends only**: nothing is closed, and every alert goes to an analyst.
Full narrative: `docs/pm/01_Project-Charter.md`. Shared facts (guardrails, architecture decisions, open items) are sourced from `docs/pm/16_PM-Context.md` — check there before trusting a stale restatement elsewhere.

## 2. Non-negotiable guardrails
1. **The AI never makes the final call.** The model produces a probabilistic risk score; fixed, versioned, auditable rules turn it into a disposition. In Phase 1 every disposition is a recommendation reviewed by an analyst.
2. **Any red flag forces escalation**, regardless of the risk score produced. A strong sanctions match, PEP hit, adverse media, or known laundering pattern always wins.
3. **Failures never become False Positives.** Missing evidence, a failed step or a failed screening sends the alert to Medium (Hold) with the error reason, never to False Positive.
4. **No raw PII outside the Secure Enclave.** Watchlist screening runs inside a secure, ephemeral enclave that briefly accesses raw PII solely to execute the check; only tokenized identifiers and the match results (score, type, list, version) leave the enclave. Encryption keys never leave the key management service, and identity is revealed only to authorized analysts, with every reveal logged.
5. **Read-only, non-destructive by design.** The system never writes to, updates, or deletes source-system data.
6. **No ground-truth leakage.** Evaluation labels used to measure accuracy are never shown to the system at decision time.
7. **The LLM never supplies facts.** Numbers, dates and amounts in every narrative come from the evidence through placeholders; deterministic checks reject anything else.

If a change touches one of these, stop and ask.

## 3. Layer rules
- **No LLM vendor SDK outside `src/typology_core/adapters/llm/`.** Every agent talks to the `LLMModelPort` interface, never to `azureClient`/`bedrockClient`/etc. directly. Any other file importing an LLM vendor SDK package is a guardrail violation, not a style nit.
- **Routing never touches an LLM.** `src/typology_core/orchestration/routing.py`, `red_flags.py` and `failsafe.py` apply fixed, versioned rules over `risk_score`/`pattern_signals`/`screening_result`/`evidence_complete`. They never import or call the model port. The disposition comes from rules, not from a model call. (The graph in `orchestration/graph.py` may start the Narrative Generator, which runs only after `routing_decision` is set and cannot change it.)
- **Nothing in `src/` imports `services/`.** `services/enclave` and `services/relink` are separate, independently deployed services reached only through their own ports/adapters, never imported as library code from `src/typology_core/`.
- **Production entry points live in `src/typology_core/batch/`** and are started only through the `typology-batch` command defined in `pyproject.toml`. `scripts/` is developer tooling only (sprint activation, doc sync, synthetic fixture generation). Nothing in `src/` imports from `scripts/`, and no script may run the pipeline or read the bank's alert table.
- **HLD code samples are pseudo-code.** The code examples in `05_Typology-AI-Core-High-Level-Design-V2.md` are written TypeScript-style for illustration only. Implement them in Python; never copy TypeScript syntax.

## 4. Paths you must not change
Must match the `.claude/settings.json` deny list:
- `evaluation/golden/**` — golden data is versioned and owned by the AML SME; never edited by an agent.
- `config/rules/**`, `config/playbooks/**`, `config/masking/**` — governed configuration (routing/pattern thresholds, evidence playbooks, PII masking rules).
- `.claude/settings.json`, `CLAUDE.md` — session controls; changed deliberately, not as a side effect of a feature change.
- `.env` is not readable by the agent at all (secrets).

Ask before touching (elevated concurrence, per AI SDLC §3): `services/enclave/**`, `services/relink/**`, `infra/policies/**`, `db/roles/**` — Secure Enclave, PII handling, and permission/role surfaces.

## 5. How a session runs
PLAN → CONCUR → ACT → VERIFY → COMMIT → EVIDENCE (`06_AI_SDLC_Development_Build_Phase.md` §4). No session starts before the Session Register (`.claude/memory.md`) is committed for this sprint and Gate G2 is signed.
1. **PLAN** — propose files, design changes, dependencies, tests and steps.
2. **CONCUR** — where a review gate applies (set at session-planning time: Auto-approved / Standard / Elevated), the reviewer approves or adjusts the plan before ACT. Record the CONCUR (approver, date, approved plan) in the Session Register before ACT.
3. **ACT** — implement only the approved session scope.
4. **VERIFY** — unit, integration, static/security and applicable AI-specific tests.
5. **COMMIT** — only after VERIFY passes; one commit per session (or WBS task).
6. **EVIDENCE** — commit IDs, git diff, test results, decisions and exceptions, evaluation evidence.

**Stop-and-re-classify rule (§3):** if schema, API-contract, PII, security or permission impact appears mid-build on a session planned as Auto-approved, stop and get it re-classified (to Standard or Elevated) before ACT continues. Log the re-classification in the sprint change log.

## 6. Commit message format
`P<phase>-M<milestone>-S<sprint> S<session> T<task>: <summary>`, e.g. `P1-M1-S01 S1 T2: add Secure Enclave screening port`.
Sprint numbers restart at `S01` each milestone. One commit per session or WBS task — don't batch unrelated tasks into a single commit message. Commits outside a coding session use S0 T0 (e.g. `P1-M1-S01 S0 T0: ...`).

## 7. Data rules
- Synthetic / de-identified data only outside the Secure Enclave.
- Zero raw PII outside `services/enclave` — not in logs, traces, LLM inputs, or evidence records.
- PII is masked by default (`config/masking/`); nothing bypasses masking without an explicit, logged enclave reveal.
- Never log evidence payloads. Trace what happened (tool calls, versions, outcomes), not the raw evidence content.
- Evaluation labels (ground truth) are never shown to the system at decision time — see guardrail 6.

## 8. Commands
- **Install deps:** `uv sync`
- **Lint:** `uv run ruff check .`
- **Format check:** `uv run ruff format --check .`
- **Tests:** `uv run pytest`
- **Type-check:** not yet configured — no type checker is wired up in this repo today.
- **Eval harness:** not yet implemented — `evaluation/harness/run_evals.py` is currently a stub; see `06_AI_SDLC_Development_Build_Phase.md` §5 for what Stage 4 evaluation must cover once it's built.
