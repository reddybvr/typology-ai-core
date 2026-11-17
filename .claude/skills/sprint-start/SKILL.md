---
name: sprint-start
description: Scaffold a new sprint's starting artifacts (spec, audit spec, comprehension grid) at Stage 1 / Gate G0-G1 of the AI SDLC.
---

Given a Sprint ID (format `P<phase>-S<sprint>`, e.g. `P1-S03`):

1. Confirm the Sprint ID and which milestone it belongs to
   (see `docs/typology_core/code_builder/03_MVP-build.md` for milestones M0–M5).
2. Read Stage 1 in `docs/typology_core/06_AI_SDLC_Development_Build_Phase.md`
   for what the specification and audit specification must contain
   (acceptance criteria, audit criteria, golden-data versioning — all
   written before any implementation).
3. Copy `docs/typology_core/pm/17_sprint_spec_template.md` to
   `docs/typology_core/pm/<SprintID>_spec.md` and fill in the header and
   Parts 1–4 with the user.
4. Copy `docs/typology_core/auditor/11_sprint_spec_audit_template.md` to
   `docs/typology_core/auditor/<SprintID>_spec_audit.md` and fill in the
   header and Parts 1–4 with the user.
5. Copy `docs/typology_core/scrum_planner/10_comprehension_grid.md` to
   `docs/typology_core/scrum_planner/<SprintID>_comprehension_grid.md` and
   prompt the user to complete the readiness checks and sign-off.
6. Present all three created files to the user for review before treating
   Gate G0/G1 as passed. Do not proceed to Stage 2 (Session/WBS Planning)
   without explicit confirmation.
