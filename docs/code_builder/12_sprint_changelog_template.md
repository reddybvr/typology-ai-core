# Sprint Change Log — Template

**Project:** Typology AI Core
**Artifact name per sprint:** `<SprintID>_changelog.md` (AI SDLC §12; e.g. `P1-M1-S02_changelog.md`)
**Used:** throughout the sprint, from the moment the sprint and audit specifications are approved (Gate G1). Reconciled at sprint close (Gate G7, AI SDLC §16).
**Template version:** 2.1
**Last updated:** 2027-01-01
**Changes in v2.1 (2027-01-01):** finding-ID series added to the Description guidance (lesson P1-M1-S01-L4, 15_lessons_learned_register v1.4); artifact name aligned with the `<SprintID>_<artifact>.md` convention. Entry fields unchanged.

The change log records material changes to specification, scope, plan, or approved code after initial approval, so the Session Register (AI SDLC §3) and the audit trail remain reconcilable. It is evidence: an input to the Independent AI Audit (AI SDLC §7) and to the Lessons Learned Register (AI SDLC §14).

*CRITICAL MANDATE: Apply the strict ISO-8601 UTC timestamp format `[YYYY-MM-DDTHH:MM:SSZ]` to every entry header below, so entries parse in linear order across sprints.*

---

## Sprint metadata

*   **Sprint ID:**
*   **Milestone (MVP-build §4):**
*   **Change log owner:**

---

## What must be logged (AI SDLC §12)

- Any change to the sprint specification or audit specification after the coding agent begins work
- Any deviation from an approved PLAN identified during CONCUR or VERIFY
- Any remediation performed in response to a FAIL or PASS WITH CONDITIONS audit outcome
- Any change to acceptance criteria, evaluation thresholds, or audit weightings
- Any post-gate hotfix applied before the next sprint's specification is issued

---

## Change log entries

[Template Entry Form] — copy the block below once per change and fill it in.

```markdown
## [YYYY-MM-DDTHH:MM:SSZ] — [Item changed]
*   **Item changed:** [The artifact or item changed, e.g. sprint specification, audit specification, approved PLAN, evaluation threshold, code]
*   **Description:** [What changed. For a remediation, include the Finding ID from its series: `<SprintID>-DR-Fnn` (audit dry run), `<SprintID>-Fnn` (G5 auditor; the report's IDs are authoritative), `<SprintID>-PMnn` (PM-raised). IDs are never reused or renumbered (AI SDLC §13)]
*   **Reason:** [Why it changed]
*   **Approved by:** [Name and role of the approver]
*   **Related Session/Task:** [Session and WBS task IDs from the Session Register (AI SDLC §3)]
---
```

The fields represented above are the required schema in AI SDLC §12 and are not varied without updating that section first.
