# Sprint Comprehension Grid — Template

**Project:** Typology AI Core
**Artifact name per sprint:** `sprint_<ID>_comprehension_grid.md`
**Used:** at the beginning of each sprint, during AI SDLC Stage 1 (Development Specification), before Stage 2 (Session / WBS Planning) begins.
**Template version:** 1.0
**Last updated:** 2026-11-07

---

## Header

| Field | Entry |
| :--- | :--- |
| Sprint ID | |
| Milestone (MVP-build §4) | e.g. M2 — Foundation |
| MVP build steps in scope (MVP-build §3) | e.g. Step 0, Step 1 |
| Sprint specification | `sprint_<ID>_spec.md` |
| Sprint audit specification | `sprint_<ID>_spec_audit.md` |
| Concurrence for this milestone (MVP-build §4) | Standard / Elevated — Security Engineer / Elevated — AML SME |
| Prepared by / date | |

---

## Part 1 — Readiness checks

Every check comes from the project documents. Each must be **Yes** before the grid is signed.

| # | Check | Source | Yes / No | Evidence / reference |
| :--- | :--- | :--- | :--- | :--- |
| R1 | Golden alerts for this feature received from the AML SME: input, expected disposition, expected reason, rule tested | MVP-build §4 (M1), §7; Project-Initiation §5 | | |
| R2 | The coding agent can read but not change the golden data | MVP-build §4 (M1) | | |
| R3 | Sprint specification written, with functional and non-functional acceptance criteria | AI SDLC §2 | | |
| R4 | Sprint audit specification written before the coding agent sees the implementation | AI SDLC §2 | | |
| R5 | Evaluation harness (golden dataset, test fixtures) drafted or co-reviewed with the specifications, not after coding | AI SDLC §2 | | |
| R6 | Lessons Learned Register reviewed; lessons applied are listed in Part 2 | AI SDLC §14 | | |
| R7 | Previous sprint's retrospective held | AI SDLC §11 | | |
| R8 | Inputs this milestone depends on are available (e.g. playbooks before M3; thresholds before M4/M5; read access to the alert table; API gateway or mock; public watchlist files; sandbox LLM or stub adapter) | MVP-build §7 | | |

---

## Part 2 — Understanding check

One row per item in the sprint specification, plus each exit check for this milestone in MVP-build §4. Each row states where the item comes from and how the team understands it, so gaps are found before planning starts.

| ID | Item (requirement, acceptance criterion, exit check, guardrail or lesson) | Source (document and section) | Our understanding | Open question | Answer / decision | Confirmed by | Status (Open / Confirmed) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| U1 | | | | | | | |
| U2 | | | | | | | |
| U3 | | | | | | | |

### Guardrail rows (include every sprint; mark N/A where not affected)

| ID | Item | Source | Our understanding | Open question | Answer / decision | Confirmed by | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| G1 | The AI never makes the final call; in Phase 1 every disposition is a recommendation reviewed by an analyst | Project-Charter §8.1 | | | | | |
| G2 | Any red flag forces escalation, regardless of the risk score | Project-Charter §8.2 | | | | | |
| G3 | Failures never become False Positives; they go to Medium with the error reason | Project-Charter §8.3 | | | | | |
| G4 | No raw PII outside the Secure Enclave; keys never leave KMS; every reveal logged | Project-Charter §8.4 | | | | | |
| G5 | Read-only; the system never writes to, updates or deletes source-system data | Project-Charter §8.5 | | | | | |
| G6 | No ground-truth leakage: evaluation labels never shown to the system at decision time | Project-Charter §8.6 | | | | | |
| G7 | The LLM never supplies facts; placeholders and deterministic checks | Project-Charter §8.7 | | | | | |
| G8 | Out of scope for Phase 1 — not built in this sprint | MVP-build §5 | | | | | |

---

## Part 3 — Sign-off

| Role | Name | Date | Confirms |
| :--- | :--- | :--- | :--- |
| Engineering Lead / Architect | | | Readiness checks complete; technical items understood |
| AML SME | | | Golden data, business rules and routing items understood |
| Elevated role, where MVP-build §4 requires (Security Engineer for M4; AML SME for M5) | | | Elevated items understood |

Stage 2 planning begins once all readiness checks are **Yes** and no row in Part 2 is **Open**.
