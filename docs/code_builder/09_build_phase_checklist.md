# Build-Phase Checklist: Guardrails, Data Leakage, Injection

**Project:** Typology AI Core
**Version:** 1.0
**Last updated:** 2026-11-11
**Owner:** PM / Engineering Lead
**Applies to:** every sprint in the AI SDLC build phase ([`06_AI_SDLC_Development_Build_Phase.md`](../06_AI_SDLC_Development_Build_Phase.md))

---

Completed and attached at G4, before the Stage 5 audit; also a Stage 6 condition. An item that cannot be marked complete blocks the gate.

**Guardrails**
- Refusal behaviour defined for out-of-scope, unsafe or policy-violating requests
- Bypass/jailbreak resistance tested, not assumed
- Escalation/fallback defined when the agent cannot complete safely
- Guardrail events logged and traceable to a request/session
- Guardrail rules versioned and matching the audit specification

**Data leakage**
- No PII, secrets, credentials or internal data in prompts, logs, traces or evaluation files without masking
- Retrieval and tool outputs scoped to the session's authorisation boundary
- Outputs tested for disclosure of training, prior-session or other-tenant data
- Provider data-retention and training-use terms confirmed
- Logging and observability (AI SDLC Stage 1) not a leakage path

**Data / prompt injection**
- Untrusted input (user, retrieved, tool, external) treated as data, not instructions
- Tested against direct and indirect injection, including inside retrieved/tool content
- Tool calls constrained (allow-listed actions, parameter validation)
- Injection attempts detected and logged as guardrail events, not silently absorbed
- Harness includes injection cases for this feature's surface

