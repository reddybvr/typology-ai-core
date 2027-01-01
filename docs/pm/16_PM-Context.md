# PM Context — Typology AI Core

**Purpose of this document:** A single working reference for the project manager — the architectural decisions already resolved, the open questions still outstanding, the C-suite pressure points to expect, and the governance frameworks needing alignment.

**Document type:** PM Context
**Version:** 2.4
**Last updated:** 2027-01-01
**Owner:** PM
**Depends on / cross-referenced by:** Project Charter, Project Initiation Document, MVP Definition, Project Playbook, High-Level Design V2, AI SDLC Build Phase

---

#### 0. Document Status & Source of Truth

This document is designated the **source of truth for shared facts** across the Typology AI Core document set — architectural decisions, open decisions, financial framing, and stakeholder positioning. The Charter, Project Initiation Document, MVP Definition, Playbook and High-Level Design each restate relevant facts for their own audience, but where a shared fact changes (e.g., an architectural decision resolves, an open item closes, a guardrail is revised), it should be updated here first, logged in the Change Log below, then propagated to the other documents per their "Depends on" listings.

The decisions recorded in version 0.2 were developed through internal working reviews (PM-led) and recorded directly in this document from 2026-10-31. No separate review-findings document exists; this document is the record.

##### Change Log

| **Date** | **Doc changed** | **Section** | **Change** | **Updated by** |
| :--- | :--- | :--- | :--- | :--- |
| 2027-01-01 | M1_audit_payload_template (v0.6); 12_sprint_changelog_template (v2.1); CLAUDE.md §5; 00_Project-Readme (repo copy to v0.6) | Lessons applied before next sprint | P1-M1-S01 lessons applied ahead of the next sprint's G0 (15_lessons_learned_register v1.4): L2 — no coding session starts until the Session Register is committed and G2 signed (CLAUDE.md §5); L3 — every issued audit report saved as `_v<n>` before follow-up questions; L4 — three finding-ID series `DR-Fnn` / `Fnn` / `PMnn` (payload and changelog templates); L5 — payload block 2.9 required when the spec names a self-check, plus a spec-to-payload check at G1. Payload block 2.3 commit pattern corrected to `<SprintID> S<n> T<n>:`; changelog template artifact name aligned to `<SprintID>_changelog.md`. Repository README brought to v0.6 (the 2026-12-17 change had reached the project copy only) | PM |
| 2026-12-31 | sprint P1-M1-S01 changelog, retrospective, handshake; `docs/pm/P1_milestone_retrospective.md` (formerly `G1_Vision_Decoupling_Retrospective.md`) | G6; G7; G8; rename | Gate G6 (Quality Gate) **PASS**, 2026-12-28, against 08_definition_of_done steps 1–8, with disclosed exceptions at steps 2 and 5 (changelog 2026-12-28T23:59:00Z, corrected 2026-12-29T00:05:00Z: M1 exit checks U12 partly met, U13 interim control only; M1 not closed). Gate G7 (Retrospective) passed 2026-12-31: `P1-M1-S01_retrospective.md` v1.0; lessons P1-M1-S01-L1 to L5 logged (register v1.4). Gate G8 (Handshake) passed 2026-12-31: `P1-M1-S01_handshake.md` v1.1 (v1.0 Parts 1–2 corrected the same day) — WBS 1–5 Done; nothing deferred (AC 4's boundary-value clause is a manual check by design, evidenced in the label self-check). Sprint folder moves to `docs/sprints/closed/P1-M1-S01/`. Milestone retrospective renamed `P1_milestone_retrospective.md` ("G1" clashed with sprint gate G1; earlier references to the old name mean this file), v0.5: M1 status updated | PM |
| 2026-12-31 | PM Context §2; 15_lessons_learned_register (P1-M1-S01-L1); sprint P1-M1-S01 retrospective (L1) | Single-person sign-off — compensating control (2) | Decision: control (2) "each gate is signed on a different day from the work it approves" is **replaced** by a **review note**: each gate sign-off records one line stating what was checked and what was found (e.g. "criteria 1–11 checked against the evidence; no gaps"). Reason: a waiting day per gate is not workable for one person and was broken at G1, G2, G4 and G6 in P1-M1-S01. Applies from G7 of P1-M1-S01 onward; the earlier exceptions stay recorded as history. Controls (1) and (3) unchanged | PM |
| 2026-12-28 | sprint P1-M1-S01 changelog; `.claude/memory.md`; evidence (`P1-M1-S01_label_selfcheck.md`); `docs/sprints/active/P1-M1-S01/P1-M1-S01_audit_report.md` | G2; G4; G5 | Gate G2 (Plan) signed late on 2026-12-28 — after Session 1 had already run (2026-12-23) and after G5 (2026-12-26); recorded as a known late gate, not independently verified by the G5 auditor (`P1-M1-S01_changelog.md` 2026-12-28T23:55:00Z; finding PM02). Gate G4 (Stage 4 Evaluation) passed 2026-12-26: build-phase checklist drafted and approved same day — **exception to compensating control (2)** noted retroactively on 2026-12-28 (not recorded as an exception at the time). Gate G5 (Independent Audit) outcome: **PASS WITH CONDITIONS** (98/100; one open finding, P1-M1-S01-F05 — AML SME self-check on criterion 6 not recorded on a separate day from authoring, raised in a corrected report after the PM queried criterion 6). F05's condition resolved 2026-12-28 by an AML SME self-check (`P1-M1-S01_label_selfcheck.md`): 0 discrepancies across all 20 labels, independently confirming the auditor's dimension 08 re-derivation. Audit report's human-approver row signed (reddybvr, 2026-12-28) | PM |
| 2026-12-22 | sprint P1-M1-S01 (spec, spec audit, grid, changelog) | G1 | P1-M1-S01 G1 passed: spec v1.0 and spec audit v1.0 approved by the PM / Engineering Lead and AML SME (single-person sign-off, §2); ADR-001 v0.3 approved 2026-12-21; grid v1.2 (v1.1 review row signed). **Exception to compensating control (2):** signed on the same day as the spec v0.7 / audit spec v0.6 reference corrections (no criterion, weight or threshold changed); recorded in the P1-M1-S01 changelog for the G5 auditor | PM |
| 2026-12-22 | PM Context (change log); sprint P1-M1-S01 changelog, evidence (golden_v1_pr.md) | Branch protection — correction | Correction: the `master` branch-protection setting "PR required, 0 approvals" was **decided** on 2026-12-18 (row below) but **applied** on 2026-12-22, before PR #4 was merged (`required_approving_review_count: 0`, `require_code_owner_reviews: false`; evidence `P1-M1-S01_golden_v1_pr.md`). A pull request was required throughout, so the traceability control held. Spec criterion 9 and grid R2 and R8 keep the 2026-12-18 decision date; the P1-M1-S01 changelog records this correction. The 2026-12-18 row is left as history | PM |
| 2026-12-21 | evaluation/golden/v1/ (file moved); ADR-001 §6; sprint P1-M1-S01 spec (criterion 10), spec audit (dimension 05), evidence (golden_v1_pr.md, pii_review.md) | F01; G1 prep | Finding P1-M1-S01-F01 closed: AML SME moved and committed `golden_v1.csv` from `evaluation/golden_v1/v1/` to `evaluation/golden/v1/` (commit `6d1550f`), matching spec Part 4.1. ADR-001 approved (v0.3): single-person sign-off recorded for reddybvr, 2026-12-21; stale "independent co-signer" wording in spec criterion 10 and audit-spec dimension 05 corrected to match. G1 sign-off on the spec and audit spec themselves still pending | PM |
| 2026-12-21 | repo-structure-proposal §3, §4 #13, #17, §5; 06_AI_SDLC §6; M1_audit_payload_template.md; sprint P1-M1-S01 files (grid, spec, spec audit, audit payload) | Sprint folder path | PM confirmed `docs/sprints/` (not repo-root `sprints/`) is the correct location. `sprints/active/P1-M1-S01/` (and its `evidence/` subfolder) moved to `docs/sprints/active/P1-M1-S01/`; all path references in the documents listed updated to match. Repo proposal v0.6, AI SDLC v1.5, audit payload template v0.5, spec v0.6. The 2026-12-20 row below (which states the opposite root-level path) is left unchanged as history | PM |
| 2026-12-20 | sprints/active/P1-M1-S01/P1-M1-S01_comprehension_grid.md; G1_Vision_Decoupling_Retrospective.md | G0; milestone status | P1-M1-S01 G0 passed: comprehension grid v1.0 signed by the PM / Engineering Lead and AML SME (single-person sign-off, accepted risk §2); R1 evidence updated to PR #3 (merged 2026-12-19). G1 Retrospective v0.4: M1 status set to "In progress"; correction row added for later MVP / PID / PM-Context versions | PM |
| 2026-12-20 | 06_AI_SDLC header; repo-structure-proposal §3, §5, §6; 15_lessons_learned_register; sprint P1-S01 files | Sprint ID | Sprint ID format changed from `P<phase>-S<sprint>` to `P<phase>-M<milestone>-S<sprint>` so the milestone is visible to reviewers and auditors; sprint numbers restart at S01 in each milestone. P1-S01 renamed P1-M1-S01 (grid 0.8, spec 0.5, audit spec 0.5); KB files moved from `sprints/M1/P1-S01/` to `sprints/active/P1-M1-S01/` to match the repository; AI SDLC v1.4, repo proposal v0.5, lessons register v1.3. Earlier change-log rows keep the old ID as history | PM |
| 2026-12-20 | 06_AI_SDLC §6; repo-structure-proposal §3, §4 #13, §5; sprints/M1/P1-S01/ (grid, spec, audit spec) | Sprint folders | Version 1.3 of AI SDLC, 0.4 of repo proposal, P1-S01 grid 0.7, spec 0.4, audit spec 0.4. Repository uses `sprints/backlog/`, `sprints/active/<SprintID>/` and `sprints/closed/<SprintID>/`; evidence path is `sprints/active/<SprintID>/evidence/`; the sprint folder moves unchanged to `closed/` after G8; audit reports cite paths relative to the sprint folder. Commit convention for work outside a coding session: `<SprintID> S0 T0:` (audit finding P1-S01-F04, option A) | PM |
| 2026-12-18 | PM Context §2; 15_lessons_learned_register.md; ADR-001 §6; sprints/M1/P1-S01/ (grid, spec, audit spec) | Sign-off model | Decision: one person (PM / Engineering Lead) holds all manual sign-off roles in the Phase 1 build; the Independent Reviewer role (2026-12-17 row) is withdrawn. Recorded as an accepted risk with compensating controls in §2. Branch protection on `master` changed to PR required with 0 approvals. Lessons register v1.2 (note on M0-L1); ADR-001 v0.2 (§6); P1-S01 grid v0.6, spec v0.3, audit spec v0.3 updated to match | PM |
| 2026-12-17 | sprints/M1/P1-S01/ (new) | P1-S01 Stage 1 artifacts | Added drafts for the first M1 sprint: P1-S01_comprehension_grid.md v0.5, P1-S01_spec.md v0.2, P1-S01_spec_audit.md v0.2 (all unsigned; G0/G1 pending) and golden_v1.csv (20 alerts, labels approved by the AML SME 2026-12-17; ruleset v0.1). Spec Part 4.4 records the AML SME's rule 6 interpretation: `POSSIBLE_INJECTION` does not block FP in Phase 1; to be re-assessed before auto-close | PM |
| 2026-12-17 | 00_Project-Readme.md | Header; Open items | Version 0.6. Removed "a named approver for the G6 quality gate" from the first open item, now resolved in PM Context §2 | PM |
| 2026-12-17 | PM Context | §2 | G6 quality-gate approver resolved: the Independent Reviewer role (human, separate from the maker) approves G6 and is the independent checker for M1 (golden labels, ADR-001 co-signer, G5 human reviewer, M1 close approver), closing the gap in lesson M0-L1. Convention set: documents refer to roles, and name the AI model where an AI performs a stage; personal names appear only in sign-off tables | PM |
| 2026-12-17 | repo-structure-proposal.md | Header, §3, §5 | Version 0.3. Status updated: branch `feature-repo-structure` merged to `master` on 2026-12-08; §3 tree date corrected to 2026-11-26 (last structure change); §5 records `master` as the default branch (earlier drafts said `main`) for branch protection, CODEOWNERS reviews and CI | PM |
| 2026-12-13 | Sprint scope (M1, M2) | Table-creation order | Decision: the L5 item "table-creation order" (2026-11-18 row) is reassigned from the first sprint to the acceptance criteria of the first M2 — Foundation sprint, because the PostgreSQL tables are Step 0/1 scope (MVP §3–§4; HLD §3a). The first sprint (P1-S01, M1) has no database scope and lists it as out of scope. The 2026-11-18 row is left as history | PM |
| 2026-12-12 | 15_lessons_learned_register.md | Header, intro, Register | Version 1.1. Added M0 lessons M0-L1 (Governance / guardrail gap), M0-L2 and M0-L3 (Specification gap) from G1 Vision Decoupling Retrospective §M0; lesson IDs now milestone- or sprint-prefixed and never reused; milestone retrospectives added as a source | PM |
| 2026-12-12 | 06_AI_SDLC_Development_Build_Phase.md | §1; header | Version 1.2. Added a "Gate Deliverable (Outcome)" column to the §1 Mental Model and Roles table, naming the deliverable each gate (G0–G8) produces; no other content changed | PM |
| 2026-11-26 | MVP §4; PID §6; G1 Retrospective §M0 | M0 sign-off | M0 — Alignment Gate signed off by reddybvr as Reviewer and Engineering Lead (one person, two roles; see G1 Retrospective lesson L1); status set to Complete | PM |
| 2026-11-26 | Repository, CLAUDE.md, .claude/memory-bank.md, .claude/skills/sprint-start/SKILL.md, repo-structure-proposal §3 | Structure | Removed the redundant docs/typology_core/ level; documents now sit directly under docs/ (adr, auditor, code_builder, pm, scrum_planner); references updated; 2026-11-19 row left as history | PM |
| 2026-11-26 | PM Context §0, §1.1, §1.6; README; HLD; MVP §4; PID §6 | Source of decisions | Correction: removed references to a "Review Findings and Agreed Decisions" document (31 Oct 2026) that does not exist; decisions described as recorded 2026-10-31 from internal working reviews; M0 status changed to "Decisions recorded; sign-off pending". Earlier change-log rows left unchanged as history | PM |
| 2026-11-20 | README | Document set | Gate references and file list updated to AI SDLC v1.1 | PM |
| 2026-11-20 | PM Context §1.6; HLD §3a, §3e; MVP §5; Playbook §6, §8; Charter §11; PID §8, §9; ADR-002 (new) | Retention | Long-term decision record resolved 2026-11-17 (§2) propagated: full detail 90 days; compact, append-only decision record kept 5–7 years in a separate table, period to be pinned by Compliance; ADR-002 drafted (Proposed) | PM |
| 2026-11-19 | Repository, 06_AI_SDLC_Development_Build_Phase.md, .claude/memory.md, .claude/memory-bank.md | Structure review (Section 2, folders) | Moved docs/code_builder/repo-structure-proposal.md to docs/typology_core/code_builder/ (was one level short of its siblings); documented sprints/\<SprintID\>/evidence/ as the sole EVIDENCE location in 06_AI_SDLC §6 Inputs; removed docs/sprints/, docs/prompts/, docs/archive/, docs/scriptsdocs/ (empty, untracked, no stated purpose — config/prompts/ remains the sole prompts location); added a guardrail reminder against golden-data labels (#6) and real customer/PII data (#4) to .claude/memory.md and memory-bank.md; closed finding #9 by adding the nbstripout safeguard for notebooks/ (.gitattributes filter, nbstripout dev dependency, README setup note, CI check in .github/workflows/notebook-outputs.yml) | PM |
| 2026-11-18 | Repository, CLAUDE.md | Structure review (Low items) | L1 examples/ removed; L2 batch entry point rule in CLAUDE.md §3 and typology-batch command in pyproject.toml; L3 .venv/.vscode confirmed untracked; L4 HLD code samples marked as pseudo-code in CLAUDE.md; L5 table-creation order moved to first-sprint acceptance criteria | PM |
| 2026-11-15 | Document set | Rename | Numbered every file in the document set with a reading/execution-order prefix (00_Project-Readme.md through 16_PM-Context.md); all cross-references updated across the set | PM |
| 2026-11-14 | Document set | Rename | Renamed sprint_comprehension_grid_template.md to 10_comprehension_grid.md (file is a generic template, not sprint-specific; per-sprint filled artifacts keep the `sprint_<ID>_comprehension_grid.md` name); README and AI SDLC Build Phase updated | PM |
| 2026-11-07 | Document set | New file | Added 12_sprint_changelog_template.md (v1.0), built from AI SDLC §12: what must be logged, entry form and the six required columns; audit Finding ID recorded in Description; README lists it | PM |
| 2026-11-07 | Document set | New file | Added 14_sprint_retrospective_template.md (v1.0), built from AI SDLC §11, §14 and §16 (G7), with an evidence column per question; README lists it | PM |
| 2026-11-07 | Document set | New files | Added 11_sprint_spec_audit_template.md and 13_sprint_audit_report_template.md (v1.0), built from AI SDLC §2, §7, §9, §13 and §16; README lists them | PM |
| 2026-11-07 | AI SDLC | §7, §9 | Version 0.5. Audit weights: Responsible AI / guardrails added (10); Observability 10 → 5 (Phase 1 uses PostgreSQL traces only); AI governance 10 → 5 (MRM not in Phase 1); total stays 100. Code Quality removed from the §9 audit structure (covered by Security, Testing and static analysis at VERIFY); §9 now has eleven parts matching §7 | PM |
| 2026-11-07 | AI SDLC | §17 (new), §18 | Version 0.4. Added Definition of Done (§17): nine steps (analysis, plan review, development, verification, testing, independent review, evidence and documentation, acceptance, close), each pointing to the section that defines it; no new steps. Final Build-Phase Principle renumbered §18 | PM |
| 2026-11-07 | AI SDLC | §16 (new), §1, §5, §7, §15, §17 | Version 0.3. Added Stage Gates and Remediation (§16): gates G0–G7 with approver and return point on failure; project mandatory controls taken from MVP §2 and §8; remediation rules (return to the stage where the fault started, change log entry, re-scope after two FAILs). Audit starts only after G4; §15 checklist completed at G4 and added to the auditor's inputs. Final Build-Phase Principle renumbered §17 | PM |
| 2026-11-07 | Document set | New file | Added sprint_comprehension_grid_template.md (v1.0): readiness checks, understanding check and sign-off, used at the start of each sprint (gate G0) | PM |
| 2026-11-07 | PM Context, README | Header, §2, document set | Version 0.3; change log and open decisions updated; README lists the comprehension grid template | PM |
| 2026-10-31 | All docs | Header | Version 0.2; review decisions applied across the set; HLD V2 added to the document set | PM |
| 2026-10-31 | PM Context | §1.6 | Added Phase 1 scope decisions from the architecture/MVP review | PM |
| 2026-10-31 | Charter, MVP, Playbook, HLD | Disposition | Phase 1 is recommendation only: every alert is scored and dispositioned as FP / Medium / Escalate; nothing is closed; all alerts go to analysts. Auto-close only after validation and MRM sign-off | PM |
| 2026-10-31 | Playbook, MVP, HLD | Routing | Two score thresholds set by the AML SME; six-rule routing order (red flag > evidence failure > partial match > score band) | PM |
| 2026-10-31 | Charter, Playbook, MVP, HLD | Fail-safe | Evidence-completeness check added; any step failure or incomplete evidence → Medium (Hold) with error reason, never FP | PM |
| 2026-10-31 | Charter, PID, MVP, Playbook, HLD | Ingestion | Kafka removed from Phase 1. Existing process loads alerts into the DB; a new monthly batch job starts the agentic process | PM |
| 2026-10-31 | Charter, Playbook, MVP, HLD | Secure Enclave | Hit/No Hit replaced by match score, match type, list name and list version; strong → Escalate, partial → Medium, weak → no flag. Phase 1 lists: free public sanctions files; PEP and adverse media from AML SME test entries; no paid sources | PM |
| 2026-10-31 | PM Context §1.1, Playbook, HLD | Tokenization | Review gaps accepted (priority P0): keys removed from AlertState; enclave fetches raw identity itself; HMAC linking token plus encrypted ID; KMS permissions by role; audit-logged reveal for L1 and L2 | PM |
| 2026-10-31 | MVP, Playbook, HLD | Data Researcher | Fixed, versioned evidence playbooks per alert type, owned by the AML SME; no LLM-driven tool selection | PM |
| 2026-10-31 | MVP, Playbook, HLD | Narrative | Placeholders for all facts; 8 deterministic grounding checks; three configurable templates (one per disposition); template fallback instead of halting | PM |
| 2026-10-31 | MVP, Playbook | Prompt injection | Source text passed as delimited data; free text minimized; instruction-like content flagged; injection cases in the evaluation harness | PM |
| 2026-10-31 | PID, MVP, Playbook, HLD | Persistence & observability | Phase 1 uses PostgreSQL only, including step-level traces; Langfuse / OpenTelemetry deferred to Phase 2. Hot-storage open item closed | PM |
| 2026-10-31 | PID, MVP, Playbook, HLD | Retention | 90-day retention in Phase 1; evidence hash saved at decision time. Long-term retention to be reviewed before production | PM |
| 2026-10-31 | Charter, PID, MVP | Versions | Scorer, ruleset, playbook, prompt, template, LLM model, watchlist date and pipeline versions recorded on every decision | PM |
| 2026-10-31 | MVP, PID | LLM access | Phase 1 narrative starts on synthetic / de-identified data with a sandbox LLM behind the model port; real data only after VPC + DPA | PM |
| 2026-10-31 | Charter, PID | KPIs | KPIs restated by stage: Phase 1 pipeline quality, Phase 1 validation, after auto-close | PM |
| 2026-10-31 | PID, Charter | MRM | MRM engagement moved from "ahead of Phase 2" to "before auto-close"; not engaged in Phase 1 | PM |
| 2026-10-31 | PID, MVP, HLD | pgvector | pgvector and semantic similarity out of Phase 1; Phase 3 | PM |
| 2026-10-31 | PID | Regulatory clock | Alert aging and SAR timelines handled by existing functionality outside the agentic process | PM |
| 2026-10-31 | MVP, PID | Milestones | Phase 1 milestones M0–M5 defined; golden alert data prepared by the AML SME before each feature is coded (M1) | PM |
| 2026-10-31 | README | Document set | Filenames corrected; AI SDLC and HLD V2 added | PM |
| 2026-09-11 | MVP | §5 | Resolved Step 6 (Narrative Generator) dual-ownership — split into orchestration integration (Backend/Orchestration Engineer) vs. prompt/schema design (Agent/Integration Engineer) | PM |
| 2026-09-11 | All 5 docs | Header | Added version, last-updated date, owner, and cross-reference metadata | PM |
| 2026-09-11 | Charter, PID | Risk registers | Added L1 analyst adoption/workforce-impact risk + mitigation | PM |
| 2026-09-11 | Playbook | §2 | Added Phase 2 placeholder for L2 narration-sufficiency retry-cap fallback (routes to senior human reviewer queue) | PM |
| 2026-09-11 | All 5 docs | Various | Expanded acronyms (DPA, VPC, PII, SAR) on first use; added glossary pointer to Playbook §9 | PM |
| 2026-09-11 | Charter | Top | Added executive summary lead-in, sourced from talking points in this document (§5) | PM |

---

#### 1. Architectural Decision Log

##### 1.1 The PII Tokenization Paradox — RESOLVED (revised 2026-10-31)

**The conflict:** Early claims that PII is masked before any evidence enters the workflow conflicted with watchlist-screening steps requiring checks against real customer identity.

**The resolution — Secure Enclave pattern:**
1. **Identity retrieval inside the enclave** — The Data Researcher sends **only the customer ID** to the enclave. The enclave fetches name, date of birth and address itself, over a dedicated read-only route to the customer system. Raw PII never passes through an AI component.
2. **Watchlist Execution** — Inside the enclave, raw PII is screened against the watchlists (Phase 1: free public sanctions files; PEP and adverse media from AML SME test entries).
3. **Match result** — The enclave returns match score, match type (exact / fuzzy / alias / transliteration), list name and list version — not a bare Hit/No Hit.
4. **Tokenization & handoff** — The enclave produces two values per customer and returns them with the match result:
   - **Linking token:** a keyed hash (HMAC) of the customer ID — the same every time, so alerts for one customer link together.
   - **Encrypted ID:** used only to reveal identity to an authorized person.
5. **Memory wiping** — Raw PII is zeroed in memory after each check; short-lived containers; no disk, swap or logs.

**Key management and reveal (recorded 2026-10-31, priority P0/P1):**
- Encryption and decryption keys **never leave KMS**; AlertState and the database carry only the encrypted ID and its `key_id`.
- KMS permissions by role, enforced in the KMS key policy: enclave — encrypt and hash only; re-link service — decrypt only; agents, LLM and logs — no KMS access.
- A dedicated **re-link service** is the only path from token back to identity: role-based reveal for **L1 and L2 analysts**, on demand, one alert at a time, never available to AI components. Every reveal is logged in `pii_reveal_log` (analyst ID, alert ID, timestamp, reason).
- PII fields inside evidence (counterparty and beneficiary names, account numbers, wire memo content) are defined by the AML SME and Security and masked or tokenized before evidence leaves the Data Researcher.
- Key rotation and key destruction after retention (P2).

##### 1.2 Buy vs. Build — Competitive Positioning

When evaluating whether to buy an incumbent module (e.g., Verafin's Agentic AML Analyst or NICE Actimize's agentic layer):
* **Differentiator:** Incumbent agents are often narrow at launch (e.g., structuring-only) and consortium-data-dependent. Typology AI Core is deterministic-core-first with full auditability from day one, rather than a generative layer bolted onto a black-box detection engine.
* **Auditability:** Vendor black boxes dictate their own audit trails. Own-building ensures the full evidence-to-outcome chain is verifiable for regulator inquiry.

##### 1.3 Vendor Lock-In — Hexagonal Model Integration Layer

To prevent LLM vendor lock-in:
* **Model Integration Layer (Hexagonal Boundary):** The Orchestrator and specialist agents never call an LLM vendor's SDK directly. They interact through a defined internal interface ("model port"). The underlying provider (Anthropic, OpenAI, Bedrock) sits behind it as a swappable adapter.
* Swapping providers requires swapping the adapter without touching orchestration, agent logic, prompt handling, or the deterministic core.
* Phase 1 starts with a sandbox endpoint (or stub adapter) on synthetic / de-identified data; the production adapter is switched in by configuration once the vendor gate clears.

##### 1.4 Security / Network Boundary

* Database sits in a private network segment reachable only from application services; all traffic is TLS-encrypted in transit with encryption at rest.
* The Secure Enclave operates in an isolated segment with no database access; it returns results to the Data Researcher, which writes the tokenized outcome.
* **LLM Endpoint Governance:** Vendor selection requires private Virtual Private Cloud (VPC)/tenant hosting and a signed zero-retention Data Processing Agreement (DPA) before customer data touches the system.

##### 1.5 Model Risk Management (MRM) Contingency

* MRM is **not engaged in Phase 1**. MRM is engaged **before auto-close goes live**, and reviews the documented Phase 1 validation (samples, ground truth, results).
* If MRM requires a formal statistical power analysis rather than SME dataset sign-off, it will be incorporated into the auto-close approval conditions without delaying the Phase 1 build.

##### 1.6 Phase 1 Scope Decisions (recorded 2026-10-31)

Phase 1 builds the agentic process only: it scores every alert, recommends a disposition, closes nothing, and sends all alerts to analysts for review. Governance items — MRM, formal sign-offs, baseline capture — move to the review after Phase 1.

| **Area** | **Decision** |
| :--- | :--- |
| **Disposition** | Probabilistic score → deterministic disposition. FP → Auto-Close candidate, Medium → Hold, Escalation → Escalate. Two thresholds set by the AML SME (example 0.3 / 0.7). Phase 1 is recommendation only; full automation after a few months of validation and MRM sign-off. |
| **Routing order** | First match wins: (1) strong watchlist match or known laundering pattern → Escalate; (2) incomplete evidence or failure → Medium; (3) partial watchlist match → Medium; (4) above high threshold → Escalate; (5) between thresholds → Medium; (6) below low threshold, no flags, complete evidence → FP (recommendation only). |
| **Fail-safe** | Evidence-completeness check; any failure → Medium (Hold) with error reason, never FP; errors flagged on the analyst screen; failure scenarios in the test suite. |
| **Ingestion** | No Kafka in Phase 1. The existing process loads alerts into the DB; a new monthly batch job picks up newly added alerts and starts the agentic process. |
| **Evidence** | Fixed, versioned playbooks per alert type, owned by the AML SME; read-only; no LLM-driven tool selection; unknown alert type → Medium. |
| **Watchlists** | Match score / type / list / version. Free public sanctions files (OFAC SDN, UN, EU, UK HMT) refreshed before each monthly batch; PEP and adverse media from AML SME test entries; no paid sources in Phase 1. |
| **Narrative** | Three configurable, versioned templates (FP / Medium / Escalate) with alert-type sections; facts via placeholders; 8 grounding checks; template fallback filled from data fields only; narrative never affects score or disposition. |
| **Prompt injection** | Source text as delimited data; free text minimized; instruction-like content flagged; injection cases in the evaluation harness; LLM has no tools. |
| **Storage & tracing** | PostgreSQL only, including step-level traces linked by `trace_id`; automated PII scan. Langfuse / OpenTelemetry deferred to Phase 2. |
| **Retention** | Full detail 90 days; evidence hash saved at decision time. Compact, append-only decision record kept long-term (5–7 years; exact period set by Compliance) — see §2 and ADR-002. |
| **Versions** | Scorer, ruleset, playbook, prompt, template, LLM model, watchlist date and pipeline versions on every decision. |
| **LLM access** | Synthetic / de-identified data with a sandbox LLM behind the model port; real data only after VPC hosting and DPA. |
| **Evaluation** | Golden alert data prepared by the AML SME before the coding agent starts each feature; the coding agent may read but not change it. |
| **Deferred** | Analyst action model (Approve / Reject / Correction Directive), auto-close governance, MRM, automation-bias controls (with UI requirements), BRE (Phase 2), Langfuse / OpenTelemetry (Phase 2), pgvector (Phase 3). |
| **Out of scope** | Regulatory clock — alert aging and SAR deadlines stay in existing functionality. |

---

#### 2. Open Decisions Log

| **Item** | **Status** | **Owner** |
| :--- | :--- | :--- |
| **Production risk model** | **Not decided.** Build in-house vs. license from vendor. Phase 1 uses a placeholder scorer (simple weighted formula). | ML/AI Engineer + Architecture |
| **Hot-storage backend** | **Resolved (2026-10-31).** PostgreSQL is the Phase 1 store for all records and traces. pgvector not used in Phase 1. | Systems/Infra Engineer |
| **LLM vendor/endpoint** | **Not provisioned.** Evaluating Azure OpenAI vs. Anthropic on AWS Bedrock, pending private hosting + zero-retention DPA. Phase 1 starts on a sandbox endpoint with synthetic data. | CTO/CISO |
| **BRE timing** | Phase 1 uses fixed, versioned config values (threshold changes logged and approved by the AML SME). Compliance-officer-editable BRE with maker-checker, effective dating, backtesting, role restrictions and rollback is a Phase 2 deliverable. | Backend/Orchestration Engineer |
| **ROI recognition mechanism** | Reallocating freed-up analyst capacity to L2/backlog clearance rather than headcount attrition. | Finance |
| **L2 narration-retry exhaustion path** | **Placeholder set (Phase 2).** On second insufficient-narration verdict, route to senior human reviewer queue. Exact routing target, SLA, and `review_status` modeling still open. | Backend/Orchestration Engineer |
| **Long-term decision record** | **Resolved (2026-11-17).** Keep a compact, append-only decision record (about 2–5 KB per alert) for 5–7 years so an alert's score can be answered after the 90-day window. BSA record-keeping generally requires 5 years. | PM + Compliance |
| **Batch-job safeguards** | **Pending confirmation.** Wait for load completion; status-based control table; each alert processed once; resume after failure; input validation (REJECTED records reported); reconciliation; run notification; controlled reprocessing. | Backend/Orchestration Engineer |
| **Prompt-injection tools** | **Pending confirmation.** LLM Guard (runtime), Presidio (PII masking and log scanning), garak or promptfoo (testing); all free. | Agent/Integration Engineer |
| **Phase 1 KPI target owner** | **Open.** Some validation targets say "set with MRM", but MRM is not in Phase 1. Decide whether the AML SME sets Phase 1 targets. | PM + AML SME |
| **Analyst decision log** | **Open.** Validation, auto-close governance and automation-bias checks need at least a simple log of analyst decisions (alert ID, decision, time taken), while no analyst action model is planned in Phase 1. | PM |
| **LLM pinning** | **Open.** Pin the LLM model version and set temperature to 0 — recommended, not yet confirmed. | Agent/Integration Engineer |
| **`screening_result` ownership** | **To confirm.** Proposed: the enclave produces the result and the Data Researcher writes it to AlertState; the Security Engineer owns the enclave build. | Backend/Orchestration Engineer + Security Engineer |
| **G6 quality-gate approver** | **Resolved (2026-12-18; supersedes 2026-12-17).** The PM / Engineering Lead is the named human approver for G6 and signs every other manual gate (G0–G8), golden-data approval and ADR approvals; see "Single-person sign-off" below. Documents refer to roles; where an AI performs a stage, the model is named (AI SDLC §1). Personal names appear only in sign-off tables. | PM / Engineering Lead |
| **Single-person sign-off (Phase 1 build)** | **Accepted risk (2026-12-18).** One person holds all manual sign-off roles (maker and checker), contrary to lesson M0-L1. Pull requests stay required (0 approvals) for traceability. **Compensating controls:** (1) the G5 independent AI auditor (Gemini) independently re-derives every golden label and checks every sprint against its audit spec; (2) each gate sign-off carries a review note — one line stating what was checked and what was found (replaces the different-day rule, 2026-12-31); (3) an independent human reviewer is restored **before validation on real alerts** (PID §2) and before any MRM review (§1.5). | PM / Engineering Lead |
| **Evidence PII field list** | **Open.** AML SME and Security to define which evidence fields count as PII and are masked before leaving the Data Researcher. | AML SME + Security Engineer |

---

#### 3. Financial Reconciliation Framework

Financial discussions accommodate two viewpoints depending on stakeholder context:
* **Internal Capacity Model (Phase 1 Focus):** MVP built using reprioritized internal FTE capacity, moving to a variable recurring run cost in Phase 2 scaling with alert volume. Phase 1 uses no paid watchlist sources.
* **Turnkey / Capitalized Model (Enterprise Focus):** Fully loaded upfront software capitalization offset by multi-year operational efficiencies gained by reallocating L1 analyst capacity to L2 investigations.
* **Value timing:** Phase 1 value comes from shorter research time per alert (the system pre-researches every alert). Volume reduction (60–80%) arrives only after auto-close is approved.

---

#### 4. Stakeholder Question Map

| **Role** | **Will ask about** | **Where the answer lives** |
| :--- | :--- | :--- |
| **CEO** | Urgency, differentiation vs. buy | Charter §2–3, this doc §1.2 |
| **CFO** | Build/run cost, ROI, headcount, when savings arrive | Project Initiation §7, this doc §3 |
| **CRO** | Missed-laundering exposure, red-flag override, fail-safe | Charter §8–9, Playbook §5, Q&A |
| **CCO/MLRO** | Audit trail, retention, BRE governance, dataset sign-off | Playbook §3, §6, this doc §1.5–1.6 |
| **CTO** | Buy vs. build, vendor lock-in, architecture | This doc §1.2–1.3, HLD V2 |
| **CISO** | PII handling, keys, reveal controls, network boundary, hosting/DPA | This doc §1.1, §1.4, HLD V2 §5 |
| **Head of Ops / CRO** | L1 analyst workforce/adoption impact | Charter §11, Project Initiation §8 |

---

#### 5. Recommended One-Line Talking Points

* *"In Phase 1 the system recommends; it never closes. Every alert still goes to an analyst."*
* *"A wrongly auto-closed alert could mean a missed SAR — that's why any red flag forces escalation, and any system failure goes to Medium, never to False Positive."*
* *"The LLM never scores and never routes. It writes the explanation after a deterministic rule has already decided — and it never types a number; the facts come straight from the evidence."*
* *"Raw PII lives in one place for one purpose — the enclave, for the length of a screening check — and nowhere else in the system. Keys never leave KMS."*
* *"If our LLM vendor changes pricing tomorrow, we swap an adapter, not the pipeline."*
