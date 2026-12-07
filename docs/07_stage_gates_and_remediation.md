# Stage Gates and Remediation

**Project:** Typology AI Core
**Version:** 1.0
**Last updated:** 2026-11-11
**Owner:** PM / Engineering Lead
**Applies to:** every sprint in the AI SDLC build phase ([`06_AI_SDLC_Development_Build_Phase.md`](06_AI_SDLC_Development_Build_Phase.md))

---

G0 is the sprint entry gate; G1–G8 close their stages (G3 per session). A gate passes only on recorded evidence; the outcome is noted in the Session Register or audit report.

| Gate | When | Passes when | Approver | On failure, return to |
|---|---|---|---|---|
| G0 Sprint start | Start of Stage 1 | Comprehension grid signed (`<SprintID>_comprehension_grid.md`) | Engineering Lead + AML SME | Stage 1 until signed |
| G1 Specification | End of Stage 1 | Specification, audit specification, golden data / harness agreed | Engineering Lead + AML SME | Stage 1 |
| G2 Plan | End of Stage 2 | Sessions, tasks and concurrence levels approved | Engineering Lead | Stage 2 |
| G3 Session | End of each session | CONCUR given; VERIFY passed; work committed | Session concurrence owner | Same session |
| G4 Evaluation | End of Stage 4 | Thresholds met; mandatory controls pass; [`09_build_phase_checklist.md`](code_builder/09_build_phase_checklist.md) complete | Evaluation owner | Stage 3 (build fault) or Stage 1 (spec fault) |
| G5 Audit | End of Stage 5 | AI SDLC Stage 5 pass rule met | Independent reviewer + human approver | Stage where the fault started |
| G6 Quality gate | Stage 6 | AI SDLC Stage 6 conditions met; conditions resolved and approved | Named human approver | Stage of the open item |
| G7 Sprint close | After G6 | Retrospective held; lessons logged; change log reconciled | PM | Stage 7 |
| G8 Handshake | After G7 | Every item of sprint work is done, or listed as handed off to the next sprint | Sprint team | Stage 8 (next G0 waits for G8) |

**Project mandatory controls (Typology AI Core)** — from MVP-build §2 and §8; apply at G4 and G5; any failure blocks the gate whatever the score. N/A only when the sprint does not touch the control, with the reason recorded.
- 100% escalation on red-flag alerts
- 100% of failed or incomplete alerts routed to Medium, never False Positive
- Zero raw PII downstream of the Secure Enclave (database, checkpoints, traces, logs, LLM inputs)
- One complete decision record per alert, with the rule fired and every version used
- Same evidence and disposition on re-run
- Every narrative passes grounding checks or uses the flagged template fallback

**Remediation rules**
1. Return to the stage where the fault started: specification gap → Stage 1; build fault → Stage 3; missing threshold or fixture → Stage 4.
2. Re-pass every gate from the return point onward.
3. Log every remediation in the change log, with the audit Finding ID where there is one.
4. After two FAILs on one sprint, the PM and Engineering Lead re-scope it.
