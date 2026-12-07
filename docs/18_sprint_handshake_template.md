# Sprint Handshake — Template

**Project:** Typology AI Core
**Artifact name per sprint:** `sprint_<ID>_handshake.md` (AI SDLC §9)
**Used:** Stage 8 — Handshake, after Gate G7 (Sprint Retrospective) and before the next sprint's Gate G0. Required for Gate G8 — Sprint close.
**Template version:** 1.0
**Last updated:** 2026-11-16

Every item of sprint work is either confirmed done, or explicitly handed off to the next sprint — nothing is silently dropped (AI SDLC §9).

---

## Header

| Field | Entry |
| :--- | :--- |
| Sprint ID | |
| Quality Gate outcome (Stage 6) and date | |
| Retrospective | `sprint_<ID>_retrospective.md` |
| Handshake date | |

---

## Part 1 — Work item reconciliation

One row per WBS task / session item from the Session Register (AI SDLC §3).

| Item | Status (Done / Deferred) | If deferred: reason (Complexity / Resource shortage / Dependency / Scope change / Other) | Handed off to (Sprint ID) |
| :--- | :--- | :--- | :--- |
| | | | |

---

## Part 2 — Deferred item detail

For each deferred item, enough context for the receiving sprint's Stage 1 to pick it up without re-discovery.

```markdown
## Deferred: [Item name]
*   **Original sprint:**
*   **Reason deferred:**
*   **Work already done (if any):**
*   **What the next sprint needs to know to resume:**
*   **Carried to:** Sprint ID
---
```

---

## Part 3 — Sign-off (Gate G8)

| Field | Entry |
| :--- | :--- |
| All items confirmed done or handed off | [Yes / No] |
| Lessons Learned Register updated for any deferral-related lessons | [Yes / No] |
| Sprint team sign-off | [Name] — [Date] |
