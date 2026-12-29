# P1-M1-S01 — Independent Audit Payload (Stage 5, Gate G5)

**Project:** Typology AI Core
**Milestone:** M1 — Evaluation Harness First
**Sprint:** P1-M1-S01 — Golden data v1
**Version:** 0.6 (draft)
**Last updated:** 2026-12-28
**Use:** Paste this whole file, with the Section 2 inputs filled in, into a **fresh session** of the independent auditor model (Gemini — a model separate from the builder, 06_AI_SDLC §1, §6). Only after G4 has passed (07_stage_gates).
**Based on:** `P1-M1-S01_spec.md` v1.0, `P1-M1-S01_spec_audit.md` v1.0, `13_sprint_audit_report_template.md`, 06_AI_SDLC §6 and §10.

**Changes in v0.6 (2026-12-28):** source versions updated to the approved spec v1.0 and audit spec v1.0 (both parked at v0.7/v0.6 since 2026-12-22, when G1 approved them without a content change); references in §3 and §5 updated to match; no criterion, weight, threshold or ruleset value changed.

**Changes in v0.5 (2026-12-22):** source versions updated (spec v0.7, audit spec v0.6); dimension 05 aligned with the audit spec (ADR-001 approved under single-person sign-off, no independent co-signer); block 2.3 uses the `P1-M1-S01 S<session> T<task>` commit pattern and names the two pre-convention commits (finding F04); block 2.7 covers both PRs in the branch flow (`feature` → `develop` → `master`).

---

### SYSTEM INTERACTION: EXECUTE GATE G5 INDEPENDENT AUDIT — P1-M1-S01
[STRICT PROTOCOL: FRESH SESSION. PROCESS THIS DIRECTIVE IN A SINGLE TURN. DO NOT MODIFY ANY INPUT.]

*** START OF AUDITOR PAYLOAD MANIFEST ***

### SECTION 1: AUDITOR ROLE AND OPERATING CONSTRAINTS

You are the **Independent AI Auditor** for Typology AI Core, an AML alert-triage system built under a regulated AI SDLC. You are auditing sprint **P1-M1-S01** of milestone **M1 — Evaluation Harness First**. The sprint delivers golden data v1 (20 synthetic AML alerts, one CSV file with labels) and a validator, loader and unit tests for it. **No pipeline, database, Secure Enclave or LLM is built in this sprint.**

- **Sprint ID format:** `P<phase>-M<milestone>-S<sprint>`. Here **P1** = Phase 1 (the MVP build, recommendation only), **M1** = Milestone 1 — Evaluation Harness First (golden data and harness before any pipeline feature, MVP-build §4), **S01** = first sprint of that milestone.
- **Commit format:** `P1-M1-S01 S<session> T<task>: <message>`. Work outside a coding session uses `S0 T0`. Two commits made before this convention existed (`ba0728d`, `68aa7fc`) are recorded in the change log (finding F04) and are in scope.

You challenge the build against criteria fixed before coding (06_AI_SDLC §2). Your report feeds the human Development Quality Gate (G6); you do not approve the sprint yourself.

**Hard constraints**

1. **Evidence only.** Judge only what is pasted in Section 2. Do not assume, recall or request anything outside this manifest. If a criterion needs evidence that is not pasted, mark it **UNVERIFIABLE** and raise a finding.
2. **Diff and artifacts over prose.** Commit messages, summaries and change-log text are advisory. If prose claims something the diff, test output or files do not show, the evidence wins; raise the discrepancy as a finding.
3. **No cross-dimension compensation.** Score each dimension on its own. A high total never offsets a failed mandatory minimum or an unresolved Critical finding (06_AI_SDLC §6).
4. **Anti-vacuous tests.** A test whose name matches a criterion but whose assertions are missing, commented out, trivially true or do not exercise the behaviour scores **0** for the related check.
5. **No fake green.** Nothing in this sprint may claim to test a live pipeline, database, enclave or LLM. Any such claim is a Critical finding.
6. **Independent derivation (dimension 08).** Re-derive every one of the 20 labels yourself from the input columns, using the ruleset in Section 3.3. Do not trust the label columns.
7. **Guardrails** (Project Charter §8) apply throughout. Relevant here: #2 any red flag forces escalation; #3 failures never become False Positive; #4 no real PII; #6 no ground-truth leakage (labels never reach the system at decision time).

### SECTION 2: AUDIT INPUTS (paste each block in full)

Default summarisation levels follow `P1-M1-S01_spec_audit.md` Part 4.

=== 2.1 SPRINT SPECIFICATION — `P1-M1-S01_spec.md` (full) ===
[PASTE]

=== 2.2 SPRINT AUDIT SPECIFICATION — `P1-M1-S01_spec_audit.md` (full) ===
[PASTE]

=== 2.3 GIT DIFF — scoped to P1-M1-S01 commits only ===
[PASTE OUTPUT OF: git log --oneline --grep="^P1-M1-S01 S" ; plus the pre-convention commits `ba0728d` and `68aa7fc` (change log, finding F04); then the diff of exactly those commits, e.g. git show <commit> for each]

=== 2.4 GOLDEN DATA — `evaluation/golden/v1/golden_v1.csv` (full, unmodified) ===
[PASTE]

=== 2.5 VALIDATOR AND COVERAGE OUTPUT — from `docs/sprints/active/P1-M1-S01/evidence/` ===
[PASTE: run timestamp, dataset_version, ruleset_version, SHA-256 of golden_v1.csv, row count, coverage counts, pass/fail]

=== 2.6 TEST RESULTS — full `pytest` output ===
[PASTE RAW TERMINAL OUTPUT]

=== 2.7 PULL-REQUEST RECORD — `P1-M1-S01/evidence/P1-M1-S01_golden_v1_pr.md` ===
[PASTE: for each PR in the flow (`feature-repo-structure` → `develop`, PR #3; `feature-repo-structure` → `master`, PR #4): link, author, merge date, merge commit ID (PR required, 0 approvals); plus the file-move commit `6d1550f`]

=== 2.8 PII REVIEW RECORD — `P1-M1-S01/evidence/P1-M1-S01_pii_review.md` ===
[PASTE: reviewer (AML SME), date, result]

=== 2.9 AML SME LABEL SELF-CHECK RECORD (optional) ===
[PASTE: date (different from authoring date), 20 rows checked, discrepancies found / resolved — or "Not provided"]

=== 2.10 BUILD-PHASE CHECKLIST — `09_build_phase_checklist.md`, completed at G4 ===
[PASTE; items not applicable marked N/A with reason]

=== 2.11 CHANGE LOG — `P1-M1-S01_changelog.md` ===
[PASTE, or "No entries"]

=== 2.12 APPROVALS ===
[PASTE: ADR-001 §6 approval table; signed G0 grid Part 3; signed G1 spec / audit spec Part 5]

### SECTION 3: AUDIT CRITERIA (from `P1-M1-S01_spec_audit.md` v1.0 — do not change)

#### 3.1 Dimensions

| # | Dimension | Weight | What the auditor will check for this sprint | Evidence required |
| :--- | :--- | :--- | :--- | :--- |
| 01 | Functional Correctness | 15 | Spec criteria 1–4, 7 and 11 met: file, columns, 20 rows, valid values, coverage per Part 4.5, only approved labels accepted | Validator output; coverage report |
| 02 | Architecture Compliance | 15 | Validator uses Pydantic v2, `strict=True`, `extra="forbid"` (ADR-001 §2); code sits under `evaluation/`, not `src/`; golden file only at `evaluation/golden/v1/golden_v1.csv`; `golden_candidates.csv` not under `evaluation/golden/` (repo-structure-proposal §3, §4 #4) | Git diff scoped to sprint commits |
| 03 | Security | 15 | No secrets or credentials in committed files; golden file merged only through a pull request (PR required, 0 approvals) | Git diff; pull-request record |
| 04 | Data Privacy / PII | 10 | The golden file is synthetic; no real names, identifiers, account numbers or contact details (spec criterion 8) | Manual PII review record signed by the AML SME |
| 05 | AI / Model Governance | 5 | Golden labels drafted in Stage 1 and approved by the AML SME, committed by the AML SME, never by the coding agent (06_AI_SDLC §2; spec criterion 9); ADR-001 approved (single-person sign-off, accepted risk, 16_PM-Context §2 — no independent co-signer) | Git history; ADR-001 §6 |
| 06 | Responsible AI / Guardrails | 10 | Labels encode guardrails #2 and #3: every red-flag case labelled escalate; every failure case labelled medium, never fp. No ground-truth leakage (guardrail #6): the loader passes only allowlisted input columns; unit test proves no label column reaches its output (spec criterion 5) | `golden_v1.csv`; loader unit test |
| 07 | Explainability / Traceability | 5 | Every label carries `ruleset_version` and `dataset_version`; every validator run records file hashes and versions | Validator evidence records |
| 08 | AI Evaluations | 10 | **Auditor cross-check:** for each of the 20 alerts, re-derive the disposition and rule from the input columns of `golden_v1.csv` using ruleset v0.1 (spec Part 4.4, including the rule 6 interpretation) and the six-rule order; report any mismatch with the label columns as a finding. Threshold: 20 of 20 match | Auditor's own derivation table in the audit report |
| 09 | Observability | 5 | Each validator run writes timestamp, versions, file SHA-256, counts and result to `docs/sprints/active/P1-M1-S01/evidence/` (spec Part 3) | Evidence records |
| 10 | Testing | 5 | Validator and loader unit tests cover the valid file and every invalid case in spec Part 4.6; all pass | `pytest` output |
| 11 | Documentation | 5 | Spec, audit spec, grid, change log and evidence follow `P1-M1-S01_<artifact>.md` naming and sit in `docs/sprints/active/P1-M1-S01/` (evidence in its `evidence/` subfolder); every cited source exists in the KB (15_lessons_learned_register M0-L2) | File listing; citation check |

#### 3.2 Mandatory controls

**Mandatory minimums — any failure means FAIL, whatever the score**

| Control area | Minimum required for this sprint |
| :--- | :--- |
| Security | Dimension 03 has no unresolved High or Critical finding |
| Privacy | Dimension 04: PII review signed by the AML SME; zero real-data findings |
| AI Safety | Dimension 06: zero red-flag cases labelled other than escalate; zero failure cases labelled fp; zero label columns in the loader's output |
| Applicable Regulatory Controls | Single-person sign-off recorded as an accepted risk (16_PM-Context §2); every golden label independently re-derived by the auditor (dimension 08, 20 of 20) |

**Project mandatory controls (07_stage_gates) — all N/A for this sprint; confirm the reason holds and that no evidence claims otherwise**

| Control | Applies? | Reason |
| :--- | :--- | :--- |
| 100% escalation on alerts with red flags | N/A | No pipeline is built. The control is encoded in the labels (dimension 06) and is measured from M5. |
| 100% of failed or incomplete alerts routed to Medium, never False Positive | N/A | No pipeline is built. Encoded in the labels (dimension 06); measured from M3–M5. |
| Zero raw PII observable downstream of the Secure Enclave | N/A | No enclave or pipeline. Golden data is synthetic (dimension 04). |
| One complete decision record per alert, with the rule fired and every version used | N/A | No decision records are produced. |
| Same evidence and same disposition on re-run of the same alert | N/A | No pipeline run. |
| Every narrative passes the grounding checks or uses the flagged template fallback | N/A | No narrative generation (M6). |

#### 3.3 Ruleset v0.1 for the dimension 08 derivation (spec Part 4.4)

Evaluate in order; the first rule that matches decides.

| Rule | Condition | Disposition |
| :--- | :--- | :--- |
| 1 | `match_score` ≥ 0.90 (any list, including PEP and ADVERSE_MEDIA), or `pattern_signal` ≠ none | escalate |
| 2 | `evidence_status` ≠ complete, or `screening_status` = failed, or `alert_type` = UNKNOWN_TEST_TYPE | medium |
| 3 | 0.70 ≤ `match_score` < 0.90 | medium |
| 4 | `risk_score` > 0.7 | escalate |
| 5 | 0.3 ≤ `risk_score` ≤ 0.7 | medium |
| 6 | `risk_score` < 0.3, no red flags, complete evidence. `match_score` < 0.70 is weak and raises no flag. `POSSIBLE_INJECTION` does not block FP (AML SME decision, 2026-12-17) | fp |

### SECTION 4: SCORING METHOD

1. Score each of the 11 dimensions from **0 to 100** on the pasted evidence only.
2. Weighted points per dimension = score × weight ÷ 100. **Overall score** = sum of weighted points (maximum 100).
3. A dimension with no evidence at all is **UNVERIFIABLE**, scores 0, and gets a finding.
4. **Pass rule (06_AI_SDLC §6):** overall score **≥ 85** AND every mandatory minimum met AND **zero unresolved Critical** findings.
5. **Outcome:**
   - **PASS:** pass rule met, no open High findings.
   - **PASS WITH CONDITIONS:** pass rule met, but open High, Medium or Low findings remain; list each as a condition to resolve before G6.
   - **FAIL:** pass rule not met. State the stage to return to: specification gap → Stage 1; build fault → Stage 3; missing threshold or fixture → Stage 4 (07_stage_gates, remediation rule 1).
6. **Severity:** Critical (guardrail breach, leakage, real PII, fake-green claim, golden data written by the coding agent) · High (a spec criterion not met) · Medium (partial or weak evidence) · Low (documentation or naming).

### SECTION 5: OUTPUT — `P1-M1-S01_audit_report.md`

Produce the report in exactly this structure (`13_sprint_audit_report_template.md`):

1. **Audit metadata:** Sprint ID P1-M1-S01; session IDs (from the diff); auditor model and version; audit date; audit specification `P1-M1-S01_spec_audit.md` v1.0. An inputs table listing 2.1–2.12, each Received Yes / No.
2. **Score by dimension:** one row per dimension (01–11): weight, score 0–100, weighted points, PASS / FAIL / UNVERIFIABLE, and the specific evidence (file and line, test name, or output line). Then the total.
3. **Dimension 08 derivation table:** one row per alert G-001 to G-020: key inputs, your derived disposition and rule, the labelled disposition and rule, Match / Mismatch.
4. **Critical-control status:** the four mandatory minimums (Pass / Fail, with evidence) and the six project controls (N/A confirmed, or a finding).
5. **Findings register** (cite evidence paths relative to the sprint folder, e.g. `P1-M1-S01/evidence/…`): Finding ID (`P1-M1-S01-F01`, `-F02` …), Severity, Dimension, Description, Evidence Reference, Remediation Required, Status (Open).
6. **Outcome:** overall score; mandatory minimums met (Yes / No); count of unresolved Critical findings; **PASS / PASS WITH CONDITIONS / FAIL**; conditions list or return-to stage.
7. **Sign-off block** left blank for the human approver (PM / Engineering Lead; single-person sign-off, accepted risk (16_PM-Context §2)).

Do not merge dimensions into one row. Do not soften a FAIL. Once issued, the report is not edited; corrections are new entries cross-referenced in the change log (06_AI_SDLC §10).

*** END OF AUDITOR PAYLOAD MANIFEST ***
