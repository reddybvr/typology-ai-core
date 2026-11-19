# ADR-001 — Typing approach for state, node outputs and ports

**Version:** 0.1 (draft)
**Last updated:** 2026-11-19
**Owner:** Engineering Lead
**Status:** Proposed — for approval at the first sprint's G1 gate (07_stage_gates_and_remediation.md)
**Related:** 05_Typology-AI-Core-High-Level-Design-V2.md §1a, §1b, §1d, §2a–2c; 16_PM-Context.md §1.3; CLAUDE.md §3

---

## 1. Context

Typology AI Core is built in Python (system_context.md, "Tech stack"). The HLD writes its contracts in TypeScript-style pseudo-code (§1b node signatures, §2a `LLMModelPort`), so the Python form must be decided once, before code is written.

Three requirements drive the decision:

1. **Write allowlist enforced in code.** Each node may write only its own fields of `AlertState`; the HLD requires this to be "enforced in code (a schema-validation wrapper on every node's return), not just convention" (05_HLD §1a).
2. **Hexagonal boundary.** Agents talk to stable interfaces (ports), never to vendor SDKs or infrastructure directly; swapping a provider means swapping an adapter (05_HLD §2a–2c; 16_PM-Context §1.3).
3. **Validated outputs and configuration.** Narrative output must validate against a fixed schema before it is accepted (05_HLD §1d); thresholds, playbooks and templates are versioned configuration (03_MVP-build §3).

## 2. Decision

| Part of the code | Python form | Rule |
|---|---|---|
| Shared alert state (`AlertState`) | `typing.TypedDict` | LangGraph's native state type; serialises cleanly to PostgreSQL checkpoints. Contains no keys (05_HLD §1a). |
| Each node's return value | One Pydantic v2 model per node, `extra="forbid"`, `strict=True` | A `write_allowlist` wrapper validates every node's return A `write_allowlist` wrapper validates every node's return against its model before LangGraph merges it. On a violation the output is rejected (never partly applied), the event is written to `agent_status_log` with `SYSTEM_ERROR:ALLOWLIST_VIOLATION` in `flags`, and the batch continues. **Before routing** (Data Researcher, AML Specialist): the step counts as failed and routing rule 2 sends the alert to Medium (guardrail #3). **After routing** (Narrative Generator): the disposition is unchanged and the template fallback is used (05_HLD §1d). Violations are listed in the batch run summary.against its model before LangGraph merges it. On a violation the output is rejected (never partly applied), the event is written to `agent_status_log` with `SYSTEM_ERROR:ALLOWLIST_VIOLATION` in `flags`, and the batch continues. **Before routing** (Data Researcher, AML Specialist): the step counts as failed and routing rule 2 sends the alert to Medium (guardrail #3). **After routing** (Narrative Generator): the disposition is unchanged and the template fallback is used (05_HLD §1d). Violations are listed in the batch run summary. |
| Ports | `typing.Protocol` | Defined in `src/typology_core/ports/`. Adapters match by shape; `mypy --strict` checks conformance in CI. |
| Narrative output | Pydantic v2 model mirroring the 05_HLD §1d JSON Schema | `reason_codes` is a fixed enum; validation failure triggers the retry-then-template-fallback path (05_HLD §1d). |
| Configuration (rules, playbooks, masking, templates) | Pydantic v2 models, loaded by `src/typology_core/config/loader.py` | Malformed configuration fails at load time, not at decision time. The loader records each config version on the decision. |

## 3. Consequences

**Positive**
- The write allowlist becomes a test-backed control, not a code comment.
- Ports make guardrails structural: `EvidenceSourcePort` has no write method (guardrail #5); `EnclavePort` returns no identity (guardrail #4); routing has no model port (guardrails #1, #7).
- Fakes that satisfy a port make fail-safe tests simple (e.g. a failing enclave fake must produce Medium).

**Costs**
- Two typing styles (TypedDict and Pydantic) to learn; the boundary between them is the `write_allowlist` wrapper.
- Pydantic adds a runtime dependency and a small validation cost per node.

**CI must check**
- `mypy --strict` on `src/` (port conformance, types).
- import-linter contracts in `pyproject.toml`: core never imports adapters; routing never imports the LLM port; nothing in `src/` imports `services/` (CLAUDE.md §3).
- A contract test per node: returning a field outside its allowlist is rejected.

## 4. Alternatives considered

| Alternative | Why not |
|---|---|
| Pydantic for `AlertState` too | LangGraph does not validate node outputs against a Pydantic state, so the allowlist would still need a separate wrapper; adds weight with no extra control. |
| TypedDict everywhere | No runtime validation; the allowlist would rely on convention, which 05_HLD §1a rules out. |
| `abc.ABC` instead of `Protocol` for ports | Forces adapters to inherit from the port; mismatches show up only at runtime instead of in CI. |

## 5. Open points ✏️

- Confirm Python version (3.11 or later assumed, for `tomllib` and current typing features).
- Confirm whether `mypy --strict` applies to `services/` from the start or from M4.

## 6. Approval

| Role | Name | Date |
|---|---|---|
| Engineering Lead | | |