# Project README — Typology AI Core

**Status:** Working draft for internal review — this document set is not final or audited until formal sign-off (see Project Charter §13).
**Version:** 0.4
**Last updated:** 2026-11-20
**Owner:** PM

---

## What this project is

**Typology AI Core** is an agentic AI system that automates first-level (L1) research of anti-money-laundering (AML) alerts — gathering evidence through fixed playbooks, screening watchlists inside a Secure Enclave, scoring risk, and assigning every alert a disposition (False Positive, Medium, or Escalate) through fixed, deterministic rules, never model judgment. Phase 1 builds this pipeline on the monthly alert batch with a placeholder scorer and **recommends only: nothing is closed, and every alert goes to an analyst**. After months of validation and Model Risk Management sign-off, Phase 2 scales toward a live pilot with automatic closure of false positives inside a Tier-1 institution.

For the full narrative, start with **pm/01_Project-Charter.md**. The decisions behind version 0.2 are recorded in **Typology AI Core — Review Findings and Agreed Decisions** and summarized in **pm/16_PM-Context.md** §1.6.

---

## Document set overview

This project is documented across seven files plus nineteen numbered files (00–18) plus the ADRs in docs/adr/, each written for a different audience. **pm/16_PM-Context.md is the designated source of truth** for shared facts (guardrails, architectural decisions, open items, financial framing) — the other documents restate relevant facts for their own audience but should be checked against PM Context when a shared fact changes.

| **File** | **Audience** | **Use it for** | **Owner** |
| :--- | :--- | :--- | :--- |
| **pm/01_Project-Charter.md** | Full C-suite (CEO, CFO, CRO, CCO, CTO/CISO) | Vision, mission, non-negotiable guardrails, KPIs by stage, phased scope, top-level risks. Start here for executive framing. | PM / Project Sponsor |
| **pm/02_Project-Initiation.md** | PM, cross-functional stakeholders | Formal scope statement, stakeholder interest map, milestones, budget summary, governance gates. | PM |
| **code_builder/03_MVP-build.md** | Engineering team | Phase 1 build steps (Steps 0–8), milestones M0–M5, success bar, module ownership, exit criteria. | Backend/Orchestration Engineer |
| **pm/04_Project-Playbook.md** | Operations, stakeholder Q&A, new team members | Workflow, agent responsibilities, AlertState schema, Secure Enclave pattern, routing rules, glossary (§9), stakeholder Q&A bank. | PM (jointly with Backend/Orchestration Engineer and AML SME) |
| **code_builder/05_Typology-AI-Core-High-Level-Design-V2.md** | Architects, engineering leads | Node contracts, model port and adapters, database tables, enclave and BRE design. | Tech Lead / Architecture |
| **06_AI_SDLC_Development_Build_Phase.md** | Engineering team, reviewers | How each feature is specified, built, evaluated, audited and passed through the quality gate; eight stages; gates G0-G8 in 07_stage_gates_and_remediation.md; Definition of Done in scrum_planner/08_definition_of_done.md. | PM / Engineering Lead |
| **07_stage_gates_and_remediation.md** | Engineering team, reviewers | Gates G0–G8, project mandatory controls, remediation rules. | PM / Engineering Lead |
| **scrum_planner/08_definition_of_done.md** | Engineering team, reviewers | When a sprint is done — the nine-step Definition of Done. | PM / Engineering Lead |
| **scrum_planner/10_comprehension_grid.md** | Engineering team, AML SME | Template filled at the start of each sprint: readiness checks, understanding check and sign-off (gate G0, see 07_stage_gates_and_remediation.md). | PM / Engineering Lead |
| **auditor/11_sprint_spec_audit_template.md** | Engineering team, AML SME | Audit specification written before coding: criteria by dimension, mandatory controls, pass rule, auditor input preparation (Stage 1, gate G1). | PM / Engineering Lead |
| **code_builder/09_build_phase_checklist.md** | Engineering team | Guardrails, data leakage and injection checklist (G4) — completed during the build, consumed as audit evidence. | PM / Engineering Lead |
| **auditor/13_sprint_audit_report_template.md** | Independent reviewer, human approver | Audit report after evaluation: scores, critical-control status, findings register, outcome, sign-off (Stage 5, gate G5). | PM / Engineering Lead |
| **scrum_planner/14_sprint_retrospective_template.md** | Retrospective participants (AI SDLC §11) | Sprint retrospective: the six §11 questions with evidence, lessons for the Lessons Learned Register, sprint close checks (gate G7). | PM / Engineering Lead |
| **scrum_planner/15_lessons_learned_register.md** | Engineering team, PM | Lessons kept across sprints, fed by retrospectives and audit findings, reviewed at the start of each sprint. | PM / Engineering Lead |
| **code_builder/12_sprint_changelog_template.md** | Engineering team, reviewers | Sprint change log: what must be logged, entry form and the six required columns from AI SDLC §12. | PM / Engineering Lead |
| **18_sprint_handshake_template.md** | Sprint team | Stage 8 Handshake: work-item reconciliation, deferred-item detail, sign-off (gate G8). | PM / Engineering Lead |
| **pm/16_PM-Context.md** | PM (internal working reference) | Architectural decision log, Phase 1 scope decisions, open decisions log, stakeholder question map, talking points, and the **change log** tracking edits across all documents. | PM |
| **pm/17_sprint_spec_template.md** | Engineering team, AML SME | Sprint specification written before coding: scope, functional/non-functional acceptance criteria, golden data and evaluation harness (Stage 1, gate G1). | PM |

---

## How to navigate by role

* **New to the project?** Read pm/01_Project-Charter.md → pm/04_Project-Playbook.md §1 (workflow) → pm/16_PM-Context.md §1 (architectural decisions).
* **Preparing for a C-suite briefing?** pm/01_Project-Charter.md (executive summary + guardrails) + pm/04_Project-Playbook.md §8 (Q&A bank) + pm/16_PM-Context.md §4–5 (question map + talking points).
* **Building a feature?** code_builder/03_MVP-build.md §3 (build steps) and §4 (milestones), cross-checked against pm/04_Project-Playbook.md §2–5, code_builder/05_Typology-AI-Core-High-Level-Design-V2.md, and the AI SDLC process (golden data before coding; start each sprint with the comprehension grid, gate G0).
* **Tracking governance sign-off?** pm/02_Project-Initiation.md §9 (governance gates) and §8 (risk register).
* **Unsure what an acronym means?** pm/04_Project-Playbook.md §9 (Glossary) — all other documents point here rather than duplicating it.

---

## Keeping this set current

1. When a shared fact changes (architecture, guardrail, financial framing, risk), update **pm/16_PM-Context.md** first.
2. Log the change in **pm/16_PM-Context.md**'s Change Log (§0).
3. Propagate the change to any other document listed in that document's own **"Depends on / cross-referenced by"** header field.
4. Bump the **Version** and **Last updated** fields on every file touched.

---

## Open items to resolve before these documents can be considered final

* Named owners still needed in place of role placeholders (e.g., "Backend/Orchestration Engineer") in each document header, and a named approver for the G6 quality gate (see 07_stage_gates_and_remediation.md).
* No dollar figures or baseline metrics (current alert volume, cost per manual review, research time per alert) yet — needed before validation starts.
* LLM vendor and production risk model sourcing remain open decisions — tracked in pm/16_PM-Context.md §2.
* Items pending confirmation from the review (long-term decision record, batch-job safeguards, prompt-injection tools, Phase 1 KPI target owner, analyst decision log, LLM pinning) — tracked in pm/16_PM-Context.md §2.
* Formal sign-off still required from: AML SME/Business Analyst, Security Engineer, Compliance/Audit Liaison, Finance, and — before automatic closure — Model Risk Management (per pm/01_Project-Charter.md §13).
