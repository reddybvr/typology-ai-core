# P1 — Milestone Retrospective

**Version:** 0.5 (draft)
**Last updated:** 2026-12-31
**Formerly:** `G1_Vision_Decoupling_Retrospective.md` (renamed 2026-12-31, commit `8334b6c`); references to "G1 Vision Decoupling Retrospective" in earlier documents and change-log rows mean this file
**Changes in v0.5 (2026-12-31):** renamed ("G1" clashed with sprint gate G1; the file covers Phase 1 milestones); M1 status row updated for the P1-M1-S01 close
**Owner:** PM
**Status:** Living document — one section added per milestone
**Depends on / cross-referenced by:** 03_MVP-build §4; 02_Project-Initiation §6; 16_PM-Context §0, §1.6; 15_lessons_learned_register.md

---

## How this document is used

At each milestone: add a section using the template at the end, update the milestone status table, and copy new lessons into 15_lessons_learned_register.md. Earlier sections are not rewritten; later corrections are added as new rows with their date.

Status key: **Met** · **Fixed** (corrected, with date) · **Missing**

## Milestone status

| Milestone | Scope (03_MVP-build §4) | Status | Open gaps | Section |
|---|---|---|---|---|
| M0 — Alignment Gate | Build decisions settled | Decisions recorded; signed off (2026-11-26) | — | §M0 |
| M1 — Evaluation Harness First | Golden alerts and harness before each feature | In progress — P1-M1-S01 closed (G8, 2026-12-31): golden data v1 and validator delivered | Evaluation harness runner; golden-data protection (`MANIFEST.sha256`, import-linter, CODEOWNERS) | — |
| M2 — Foundation | Batch pickup, AlertState, LangGraph, PostgreSQL, traces | Not started | — | — |
| M3 — Evidence | Playbooks, evidence hash, completeness check | Not started | — | — |
| M4 — Secure Enclave | Match results, tokenization, KMS controls | Not started | — | — |
| M5 — Scoring & Routing | Pattern signals, placeholder scorer, six-rule routing | Not started | — | — |
| M6 onward | Narrative, L1 UI, end-to-end validation | To be planned | — | — |

---

## §M0 — Alignment Gate

**Reviewed:** 2026-11-26

### Expected vs actual

| # | Expected (03_MVP-build §4) | Evidence | Status | Gap / action |
|---|---|---|---|---|
| E1 | Disposition mapping decided | PM-Context §1.6 "Disposition", "Routing order" | Met | — |
| E2 | Fail-safe decided | PM-Context §1.6 "Fail-safe" | Met | — |
| E3 | Evidence playbooks decided | PM-Context §1.6 "Evidence" | Met | — |
| E4 | LLM role decided | PM-Context §1.6 "Narrative", "LLM access", "Prompt injection" | Met | — |
| E5 | PostgreSQL decided | PM-Context §1.6 "Storage & tracing", "Retention" | Met | — |
| E6 | Exit check: decisions recorded in PM-Context §1.6 | PM-Context §1.6 | Met | — |
| E7 | Source of the decisions is traceable | PM-Context §0; README; HLD Phase 1 note | Fixed (2026-11-26) | A non-existent "Review Findings and Agreed Decisions" document was cited in five documents; replaced with "internal working reviews, recorded in PM-Context §1.6" |
| E8 | M0 status matches the evidence | MVP §4; PID §6 | Fixed (2026-11-26) | "Complete" changed to "Decisions recorded (2026-10-31); sign-off pending" |
| E9 | M0 signed off: who approved, and when | Sign-off table below  | Met (2026-11-26) | Signed by one person in two roles (Reviewer, Engineering Lead); see L1  |

**Result:** M0 closed 2026-11-26 (E1–E9 all Met).

### Corrections made

| Date | Document | Version | Change |
|---|---|---|---|
| 2026-11-26 | 16_PM-Context.md | 0.7 | §0 source wording; §1.1 and §1.6 headings; correction row in the change log |
| 2026-11-26 | 00_Project-Readme.md | 0.5 | Source line; "from the review" removed from open items |
| 2026-11-26 | 05_Typology-AI-Core-High-Level-Design-V2.md | 0.5 | Phase 1 alignment note points to PM-Context §1.6 |
| 2026-11-26 | 03_MVP-build.md | 0.4 | M0 row: "Decisions recorded (2026-10-31); sign-off pending" |
| 2026-11-26 | 02_Project-Initiation.md | 0.4 | M0 row in §6: same wording |
| 2026-12-20 | 03_MVP-build.md; 02_Project-Initiation.md; 16_PM-Context.md | 0.5 / 0.5 / 0.8 | Later versions from the M0 sign-off edit on 2026-11-26 (added as a new row; earlier rows unchanged) |

### Lessons

| # | What happened | Why it matters | Corrective action |
|---|---|---|---|
| L1 | M0 was defined and marked "Complete" in the same edit, by one person | No maker-checker on a milestone | Every milestone close needs a named second approver |
| L2 | Five documents cited a source document that does not exist; it may have come in during AI-assisted drafting | An auditor would treat a reference to missing evidence as an integrity issue | Every cited source must be checkable in the repository or the project before upload |
| L3 | A status ("Complete") was written in the column meant for the concurrence level | Hides who must approve | Keep status and approver in separate fields |

### Sign-off

| Role | Name | Date |
|---|---|---|
| Reviewer | reddybvr | 2026-11-26 |
| Engineering Lead | reddybvr | 2026-11-26 |

*Both roles held by the same person; no independent second approver for M0 (see L1).*

---

## Template for the next milestone

```markdown
## §M<n> — <Milestone name>

**Reviewed:** YYYY-MM-DD

### Expected vs actual
| # | Expected (03_MVP-build §4) | Evidence | Status | Gap / action |
|---|---|---|---|---|

**Result:**

### Corrections made
| Date | Document | Version | Change |
|---|---|---|---|

### Lessons
| # | What happened | Why it matters | Corrective action |
|---|---|---|---|

### Sign-off
| Role | Name | Date |
|---|---|---|
```
