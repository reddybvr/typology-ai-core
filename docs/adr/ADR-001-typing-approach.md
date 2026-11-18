# ADR-001 — Typing approach for state, node outputs and ports
**Version:** 0.1 (draft)  **Last updated:** 2026-11-17  **Owner:** Engineering Lead
**Status:** Proposed — approve at P1-S01 G1 (07_stage_gates_and_remediation.md)

## Context
<!-- Why a decision is needed. Cite 05_Typology-AI-Core-High-Level-Design-V2.md §1a (write allowlist enforced in code), §1b, §2a. -->

## Decision
<!-- AlertState = TypedDict; node outputs = Pydantic v2 (extra=forbid, strict); config + narrative output = Pydantic v2; ports = typing.Protocol -->

## Consequences
<!-- What this makes easy, what it costs, what CI must check (mypy --strict, import-linter) -->

## Alternatives considered
<!-- Pydantic everywhere; TypedDict everywhere; ABC instead of Protocol — one line each on why not -->

## Approval
| Role | Name | Date |
|---|---|---|
| Engineering Lead | | |
