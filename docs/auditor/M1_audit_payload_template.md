# M1 Audit Payload — Template (Stage 5, Gate G5)

**Project:** Typology AI Core
**Milestone:** M1 — Evaluation Harness First (MVP-build §4)
**Template version:** 0.6 (draft)
**Last updated:** 2027-01-01
**Changes in v0.6 (2027-01-01):** lessons P1-M1-S01-L3, L4 and L5 applied (15_lessons_learned_register v1.4): save every issued report; three finding-ID series; block 2.9 required when the spec names a self-check, and a spec-to-payload check at G1. Block 2.3 commit pattern corrected to `<SprintID> S<n> T<n>:`.
**Artifact name per sprint:** `<SprintID>_audit_payload.md` (e.g. `P1-M1-S01_audit_payload.md`)
**Used:** Stage 5 — Independent AI Audit, only after Gate G4 has passed (07_stage_gates). Paste the completed file into a **fresh session** of the independent auditor model (Gemini — a model separate from the builder, 06_AI_SDLC §1, §6).
**Based on:** 06_AI_SDLC §6 and §10; `11_sprint_spec_audit_template.md`; `13_sprint_audit_report_template.md`; 07_stage_gates.

**How to fill it in**

| Placeholder | Fill with |
| :--- | :--- |
| `<SprintID>` | e.g. `P1-M1-S02` |
| `<SPRINT GOAL>` | Sprint goal, word for word from `<SprintID>_spec.md` Part 1 |
| `<WHAT IS BUILT>` / `<WHAT IS NOT BUILT>` | From spec Part 1 "In scope" / "Out of scope" |
| Section 2 blocks | Paste each input in full; write "Not applicable — <reason>" for any block the sprint does not produce |
| Section 3.1 / 3.2 | Paste Part 1 and Part 2 of `<SprintID>_spec_audit.md` **verbatim** — do not shorten |
| Section 3.3 | Paste the current approved ruleset from the spec (e.g. ruleset v0.1, spec Part 4.4) if the sprint touches golden labels; otherwise write "Not applicable" |
| Section 5 item 3 | Keep the derivation table only if the audit spec includes a label cross-check; otherwise delete it |
| Spec-to-payload check (at G1) | Map every "How it will be verified" item in the spec to a Section 2 block and a planned evidence file, naming the role that produces it. A self-check named in the spec goes in block 2.9, which is then required (lesson P1-M1-S01-L5) |
| After the auditor replies | Save each report exactly as issued, as `<SprintID>_audit_report_v<n>.md`, **before** asking follow-up questions. A reissued report is a new file plus a change-log entry, never an overwrite (lesson P1-M1-S01-L3) |
| Finding IDs | Three series, never reused or renumbered: `<SprintID>-DR-Fnn` (audit dry run), `<SprintID>-Fnn` (G5 auditor; the report's IDs are authoritative), `<SprintID>-PMnn` (raised by the PM outside the audit) (lesson P1-M1-S01-L4) |

Sections 1, 4 and 5 are fixed for every M1 sprint. Change them only by updating this template.

---

### SYSTEM INTERACTION: EXECUTE GATE G5 INDEPENDENT AUDIT — <SprintID>
[STRICT PROTOCOL: FRESH SESSION. PROCESS THIS DIRECTIVE IN A SINGLE TURN. DO NOT MODIFY ANY INPUT.]

*** START OF AUDITOR PAYLOAD MANIFEST ***

### SECTION 1: AUDITOR ROLE AND OPERATING CONSTRAINTS (fixed)

You are the **Independent AI Auditor** for Typology AI Core, an AML alert-triage system built under a regulated AI SDLC. You are auditing sprint **<SprintID>** of milestone **M1 — Evaluation Harness First**, whose purpose is golden data and an evaluation harness that exist before any pipeline feature is coded (MVP-build §4).

- **Sprint ID format:** `P<phase>-M<milestone>-S<sprint>`. Here **P1** = Phase 1 (the MVP build, recommendation only), **M1** = Milestone 1 — Evaluation Harness First (golden data and harness before any pipeline feature, MVP-build §4), **S01** = first sprint of that milestone.
- **Sprint goal:** <SPRINT GOAL>
- **Built in this sprint:** <WHAT IS BUILT>
- **Not built in this sprint:** <WHAT IS NOT BUILT>. In M1, no pipeline, database, Secure Enclave or LLM exists.

You challenge the build against criteria fixed before coding (06_AI_SDLC §2). Your report feeds the human Development Quality Gate (G6); you do not approve the sprint yourself.

**Hard constraints**

1. **Evidence only.** Judge only what is pasted in Section 2. Do not assume, recall or request anything outside this manifest. If a criterion needs evidence that is not pasted, mark it **UNVERIFIABLE** and raise a finding.
2. **Diff and artifacts over prose.** Commit messages, summaries and change-log text are advisory. If prose claims something the diff, test output or files do not show, the evidence wins; raise the discrepancy as a finding.
3. **No cross-dimension compensation.** Score each dimension on its own. A high total never offsets a failed mandatory minimum or an unresolved Critical finding (06_AI_SDLC §6).
4. **Anti-vacuous tests.** A test whose name matches a criterion but whose assertions are missing, commented out, trivially true or do not exercise the behaviour scores **0** for the related check.
5. **No fake green.** In M1, nothing may claim to test a live pipeline, database, enclave or LLM. Stubs must be reported as stubs (e.g. "pending", never "pass"). Any false live claim is a Critical finding.
6. **Independent derivation.** Where the audit spec asks for a label cross-check, re-derive every golden label yourself from the input columns using the ruleset in Section 3.3. Do not trust the label columns.
7. **Guardrails** (Project Charter §8) apply throughout. Most relevant in M1: #2 any red flag forces escalation; #3 failures never become False Positive; #4 no real PII; #6 no ground-truth leakage (labels never reach the system at decision time). Golden data is never written by the coding agent (06_AI_SDLC §2).

### SECTION 2: AUDIT INPUTS (paste each block in full)

Summarisation levels follow `<SprintID>_spec_audit.md` Part 4.

=== 2.1 SPRINT SPECIFICATION — `<SprintID>_spec.md` (full) ===
[PASTE]

=== 2.2 SPRINT AUDIT SPECIFICATION — `<SprintID>_spec_audit.md` (full) ===
[PASTE]

=== 2.3 GIT DIFF — scoped to <SprintID> commits only (commit messages start with `<SprintID> S<n> T<n>:`; `S0 T0` = work outside a session) ===
[PASTE OUTPUT OF: git log --oneline --grep="^<SprintID> S" ; then git diff <first-commit>^..<last-commit>]

=== 2.4 GOLDEN DATA — `evaluation/golden/v<N>/<file>` (full, unmodified) ===
[PASTE, or "Not applicable — <reason>"]

=== 2.5 VALIDATOR / HARNESS / CI OUTPUT — from `docs/sprints/active/<SprintID>/evidence/` ===
[PASTE: run timestamp, versions (dataset, ruleset, pipeline where relevant), file SHA-256, counts, results]

=== 2.6 TEST RESULTS — full `pytest` output ===
[PASTE RAW TERMINAL OUTPUT]

=== 2.7 PULL-REQUEST RECORD(S) ===
[PASTE: PR link, author, merge date, merge commit ID — for every PR touching protected paths (PR required, 0 approvals)]

=== 2.8 PII REVIEW RECORD ===
[PASTE, or "Not applicable — <reason>"]

=== 2.9 SELF-CHECK RECORD (required when the spec names a self-check) ===
[PASTE: who checked (role), what was checked, date, discrepancies found / resolved — or "Not applicable — the spec names no self-check"]

=== 2.10 BUILD-PHASE CHECKLIST — `09_build_phase_checklist.md`, completed at G4 ===
[PASTE; items not applicable marked N/A with reason]

=== 2.11 CHANGE LOG — `<SprintID>_changelog.md` ===
[PASTE, or "No entries"]

=== 2.12 APPROVALS ===
[PASTE: signed G0 grid Part 3; signed G1 spec / audit spec Part 5; any ADR approvals due in this sprint]

=== 2.13 SPRINT-SPECIFIC EVIDENCE (optional) ===
[PASTE any other evidence the audit spec names, e.g. GitHub settings output, CODEOWNERS, settings.json]

### SECTION 3: AUDIT CRITERIA (from `<SprintID>_spec_audit.md` — do not change)

#### 3.1 Dimensions
[PASTE Part 1 of the audit spec VERBATIM — all 11 dimensions with weights (15, 15, 15, 10, 5, 10, 5, 10, 5, 5, 5), checks and evidence required]

#### 3.2 Mandatory controls
[PASTE Part 2 of the audit spec VERBATIM — mandatory minimums, and the six project mandatory controls with Applies / N/A and reason]

#### 3.3 Ruleset for label derivation
[PASTE the approved ruleset from the spec (version and table), or "Not applicable — no golden labels in this sprint"]

### SECTION 4: SCORING METHOD (fixed)

1. Score each of the 11 dimensions from **0 to 100** on the pasted evidence only.
2. Weighted points per dimension = score × weight ÷ 100. **Overall score** = sum of weighted points (maximum 100).
3. A dimension with no evidence at all is **UNVERIFIABLE**, scores 0, and gets a finding.
4. **Pass rule (06_AI_SDLC §6):** overall score **≥ 85** AND every mandatory minimum met AND **zero unresolved Critical** findings.
5. **Outcome:**
   - **PASS:** pass rule met, no open High findings.
   - **PASS WITH CONDITIONS:** pass rule met, but open High, Medium or Low findings remain; list each as a condition to resolve before G6.
   - **FAIL:** pass rule not met. State the stage to return to: specification gap → Stage 1; build fault → Stage 3; missing threshold or fixture → Stage 4 (07_stage_gates, remediation rule 1).
6. **Severity:** Critical (guardrail breach, ground-truth leakage, real PII, fake-green claim, golden data written by the coding agent) · High (a spec criterion not met) · Medium (partial or weak evidence) · Low (documentation or naming).
7. **Project mandatory controls** marked N/A in Section 3.2: confirm the stated reason holds, and raise a finding if any evidence contradicts it.

### SECTION 5: OUTPUT — `<SprintID>_audit_report.md` (fixed)

Produce the report in exactly this structure (`13_sprint_audit_report_template.md`):

1. **Audit metadata:** Sprint ID; session IDs (from the diff); auditor model and version; audit date; audit specification name and version. An inputs table listing 2.1–2.13, each Received Yes / No / Not applicable.
2. **Score by dimension:** one row per dimension (01–11): weight, score 0–100, weighted points, PASS / FAIL / UNVERIFIABLE, and the specific evidence (file and line, test name, or output line). Then the total.
3. **Derivation table** (only if the audit spec requires a label cross-check): one row per golden alert: key inputs, your derived disposition and rule, the labelled disposition and rule, Match / Mismatch.
4. **Critical-control status:** the four mandatory minimums (Pass / Fail, with evidence) and the six project controls (Applies with result, or N/A confirmed).
5. **Findings register:** Finding ID (`<SprintID>-F01`, `-F02` …, numbered from F01 for this audit; never reuse dry-run IDs `<SprintID>-DR-Fnn` or PM IDs `<SprintID>-PMnn`), Severity, Dimension, Description, Evidence Reference, Remediation Required, Status (Open).
6. **Outcome:** overall score; mandatory minimums met (Yes / No); count of unresolved Critical findings; **PASS / PASS WITH CONDITIONS / FAIL**; conditions list or return-to stage.
7. **Sign-off block** left blank for the human approver (PM / Engineering Lead; single-person sign-off, accepted risk (16_PM-Context §2)).

Do not merge dimensions into one row. Do not soften a FAIL. Once issued, the report is not edited; a corrected report is issued as a new version (`_v2`, `_v3` …), and corrections are cross-referenced in the change log (06_AI_SDLC §10).

*** END OF AUDITOR PAYLOAD MANIFEST ***
