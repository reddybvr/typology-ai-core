# P1-M1-S01 — Build-Phase Checklist (Gate G4)

**Template:** `09_build_phase_checklist.md` v1.0
**Sprint:** P1-M1-S01 — Milestone 1: Evaluation Harness First (no pipeline, agent or LLM exists yet in this milestone)
**Date:** 2026-12-26
**Evaluation owner:** reddybvr (PM / Engineering Lead)

Most items below are N/A for the same reason the spec audit's mandatory controls table already gives (Part 2): this sprint built the golden-data evaluation harness itself, not a pipeline, agent or LLM call — there is nothing yet for most guardrail/injection items to apply to. Each N/A carries a reason, per CLAUDE.md §4; none are left blank.

## Guardrails

| Item | Status | Reason / evidence |
| :--- | :--- | :--- |
| Refusal behaviour defined for out-of-scope, unsafe or policy-violating requests | N/A | No agent or LLM in this sprint. (The validator's rejection of invalid rows — WBS 1-4 — is data validation, not agent refusal behavior; a related but separate concept.) |
| Bypass/jailbreak resistance tested, not assumed | N/A | No agent or LLM in this sprint. |
| Escalation/fallback defined when the agent cannot complete safely | N/A | No agent. Failure routing to Medium (guardrail #3) is encoded in the golden labels (spec audit dimension 06) and measured from M3-M5, once a pipeline exists. |
| Guardrail events logged and traceable to a request/session | N/A | No request/session execution occurs in this sprint. |
| Guardrail rules versioned and matching the audit specification | **Complete** | Every golden row carries `ruleset_version` (`v0.1`) and `dataset_version` (`v1`), enforced by `GoldenRow` (WBS 1) and checked by `run_validator` (WBS 5); matches spec audit dimension 07. |

## Data leakage

| Item | Status | Reason / evidence |
| :--- | :--- | :--- |
| No PII, secrets, credentials or internal data in prompts, logs, traces or evaluation files without masking | **Complete** | `golden_v1.csv` is synthetic only (AC 8); PII review signed by the AML SME, `P1-M1-S01_pii_review.md`. No prompts/logs/traces exist — no pipeline runs in this sprint. |
| Retrieval and tool outputs scoped to the session's authorisation boundary | N/A | No retrieval or tool calls in this sprint. |
| Outputs tested for disclosure of training, prior-session or other-tenant data | N/A | No model outputs exist yet — no LLM calls in this sprint. |
| Provider data-retention and training-use terms confirmed | N/A | No LLM provider calls made in this sprint. |
| Logging and observability (AI SDLC Stage 1) not a leakage path | **Complete** | `write_validator_evidence` (WBS 5) records only timestamp, versions, SHA-256, row count and coverage counts — never raw row content (CLAUDE.md §7, "never log evidence payloads"). |

## Data / prompt injection

| Item | Status | Reason / evidence |
| :--- | :--- | :--- |
| Untrusted input (user, retrieved, tool, external) treated as data, not instructions | N/A | No agent or LLM in this sprint; nothing reads `memo_text` as an instruction yet. |
| Tested against direct and indirect injection, including inside retrieved/tool content | N/A | No pipeline or agent exists yet to test. |
| Tool calls constrained (allow-listed actions, parameter validation) | N/A | No tool calls in this sprint. |
| Injection attempts detected and logged as guardrail events, not silently absorbed | N/A | No pipeline exists yet to detect or log anything. |
| Harness includes injection cases for this feature's surface | **Complete** | `golden_v1.csv` row `G-001...G-020`: `G-020` is an "instruction-like memo" case, labelled `fp` with flag `POSSIBLE_INJECTION` (spec Part 4.5) — the harness already has this case ready for when a pipeline exists to be tested against it. |

## Sign-off

Completed and attached at G4, before the Stage 5 audit (per `09_build_phase_checklist.md`'s own instruction), and recorded as a Stage 6 condition.

**Evaluation owner approval:** reddybvr (PM / Engineering Lead) **Date:** 2026-12-26 — reviewed and approved.
