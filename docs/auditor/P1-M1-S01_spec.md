# P1-M1-S01 — Sprint Specification

**Project:** Typology AI Core
**Template:** 17_sprint_spec_template.md (v1.0)
**Version:** 1.0
**Last updated:** 2026-12-22
**Status:** Approved — G1 passed 2026-12-22

Written before the coding agent sees any implementation (06_AI_SDLC §2). Any change after G1 approval is recorded in `P1-M1-S01_changelog.md` (12_sprint_changelog_template.md).

**Changes in v1.0 (2026-12-22):** approved at G1; no content change from v0.7. Signed on the same day as the v0.7 / v0.6 reference corrections: exception to compensating control (2), recorded in `P1-M1-S01_changelog.md` (2026-12-22) and 16_PM-Context v2.0.

**Changes in v0.7 (2026-12-22):** criterion 10 wording aligned with the ADR-001 v0.3 approval (single-person sign-off, no independent co-signer; 2026-12-21); Part 1 reference updated to repo-structure-proposal v0.6; version header corrected (the v0.6 note was added without a header change); v0.5 note wording corrected; notes put in newest-first order.

**Changes in v0.6 (2026-12-21):** sprint folder path corrected to `docs/sprints/active/P1-M1-S01/` (kept under `docs/`, not repo root).

**Changes in v0.5 (2026-12-20):** sprint ID renamed from P1-S01 to P1-M1-S01 (06_AI_SDLC v1.4).

**Changes in v0.4 (2026-12-20):** evidence path is now `sprints/active/P1-M1-S01/evidence/` (sprint folder moves to `sprints/closed/` after G8).

**Changes in v0.3 (2026-12-18):** single-person sign-off (accepted risk, 16_PM-Context §2) — Independent Reviewer removed from criteria 5, 6, 8, 9, the sign-off model and Part 5; the label check is the G5 auditor's independent re-derivation.

**Changes from v0.1:** one golden file with labels instead of two files (grid U5); golden data v1 drafted in Stage 1 and approved by the AML SME on 2026-12-17; column names aligned to the AML SME's layout; G-020 decided (grid U9); acceptance criteria 1–5 and 9 rewritten; criterion 11 added.

---

## Header

| Field | Entry |
| :--- | :--- |
| Sprint ID | P1-M1-S01 |
| Milestone (MVP-build §4) | M1 — Evaluation Harness First (first of the M1 sprints) |
| Sprint audit specification | `P1-M1-S01_spec_audit.md` |
| Comprehension grid | `P1-M1-S01_comprehension_grid.md` |
| Concurrence (MVP-build §4) | Standard |
| Prepared by / date | Strategic AI (Claude), Stage 1 — 2026-12-17 |

---

## Part 1 — Sprint scope

| Field | Entry |
| :--- | :--- |
| Sprint goal (one sentence) | Deliver golden data v1 — 20 AML SME-approved synthetic alerts in one versioned CSV file — with a validator that checks it and keeps its labels away from anything but the evaluator. |
| MVP feature(s) / build step(s) covered (MVP-build §3) | None directly. Supports MVP §4 M1 ("AML SME golden alerts … before each feature") and MVP §8 exit criterion 1 (golden dataset). |
| In scope | (1) Golden-data file format (Part 4). (2) Golden data v1, `evaluation/golden/v1/golden_v1.csv`: drafted in Stage 1 by the strategic AI, labels approved by the AML SME on 2026-12-17, committed by the AML SME. (3) Pydantic v2 schema, validator and input-column loader (ADR-001). (4) Unit tests on synthetic fixtures. (5) Independent re-derivation of every label against ruleset v0.1 by the G5 AI auditor (Gemini). (6) Manual PII review. (7) ADR-001 approval at G1. |
| Out of scope | Evaluation harness runner and reports (later M1 sprint). CI write protection and leakage controls — `MANIFEST.sha256`, import-linter contract, CODEOWNERS enforcement (later M1 sprint). Any pipeline code (M2 onward). Table-creation order — first M2 sprint (16_PM-Context change log, 2026-12-13). Intake cases such as duplicate alerts — added with the M2 golden increment. Golden data beyond 20 alerts. |
| Dependencies on prior sprints | None. First sprint of Phase 1. Uses only approved documents and the merged repository structure (repo-structure-proposal v0.6). |
| Independence | Delivers a complete, approved dataset and validator that stand alone even if no later sprint runs; every acceptance criterion is verified inside the sprint; the audit needs only `docs/sprints/active/P1-M1-S01/evidence/`. |

---

## Part 2 — Functional acceptance criteria

| # | Criterion | How it will be verified |
| :--- | :--- | :--- |
| 1 | `evaluation/golden/v1/golden_v1.csv` exists with exactly the columns in Part 4.2, in that order. | Validator run; output saved to evidence |
| 2 | The file has exactly 20 data rows and `alert_id` is unique. | Validator run |
| 3 | Every value is valid: `expected_disposition` ∈ {fp, medium, escalate}; `rule_tested` ∈ {1…6}; every code in `expected_reason` is in the 05_HLD §1d `reason_codes` enum; every value in `expected_flags` is in {SYSTEM_ERROR, NO_PLAYBOOK, POSSIBLE_INJECTION}; scores in [0, 1] or blank where Part 4.2 allows; `ruleset_version` = v0.1; `dataset_version` = v1; `label_status` = approved. | Validator run |
| 4 | Coverage: every routing rule 1–6 has at least 2 alerts; each fail-safe path (blocked source, empty playbook step, unknown alert type, screening failed) has at least 1 alert; each boundary value in Part 4.4 has 1 alert. | Validator coverage report, compared with Part 4.5 |
| 5 | **No ground-truth leakage (guardrail #6):** the loader returns only the input columns in Part 4.2 (allowlist); a unit test fails if any label column reaches the loader's output; no input value hints at the expected answer. | Unit test; G5 auditor check of input values |
| 6 | Every label matches ruleset v0.1 (Part 4.4) under the six-rule, first-match-wins order (MVP §3 Step 5); zero open discrepancies. | G5 auditor (Gemini) independent re-derivation (spec audit, dimension 08); AML SME self-check recorded on a different day from authoring |
| 7 | The validator and loader use Pydantic v2 models with `strict=True` and `extra="forbid"` (ADR-001 §2); unit tests pass for the valid file and each invalid case in Part 4.6. | `pytest` output in evidence |
| 8 | The golden file contains synthetic data only: no real names, identifiers, account numbers or contact details. | Manual PII review by the AML SME, recorded in evidence |
| 9 | The golden file was committed by the AML SME, not by the coding agent, through a pull request (PR required, no approval — branch protection on `master`, 2026-12-18); `golden_candidates.csv` is not under `evaluation/golden/`. | Git history; pull-request record |
| 10 | ADR-001 is approved before G1 closes (single-person sign-off, accepted risk, 16_PM-Context §2 — no independent co-signer). | ADR-001 §6 approval table |
| 11 | The validator rejects any row whose `label_status` is not `approved`. | Unit test |

---

## Part 3 — Non-functional acceptance criteria

| Area | Criterion |
| :--- | :--- |
| Performance / latency | N/A — 20 rows; no runtime component. |
| Security | No secrets, credentials or tokens in any committed file (09_build_phase_checklist "Data leakage"). |
| Observability | Each validator run writes to `docs/sprints/active/P1-M1-S01/evidence/`: run timestamp, `dataset_version`, `ruleset_version`, SHA-256 of `golden_v1.csv`, row count, coverage counts and pass/fail. No pipeline trace IDs apply in this sprint. |
| Other — sprint folder | Sprint folders: ready backlog items move from `docs/sprints/backlog/` into `docs/sprints/active/<SprintID>/` at G0; the whole sprint folder moves unchanged to `docs/sprints/closed/<SprintID>/` after G8. Audit reports cite evidence paths relative to the sprint folder (e.g. `P1-M1-S01/evidence/P1-M1-S01_pii_review.md`), so they stay valid after the move. |
| Other — versioning | Golden data is versioned (`dataset_version` = v1); every label carries `ruleset_version` = v0.1 (06_AI_SDLC §2). |
| Other — sign-off model | One person holds all sign-off roles: single-person sign-off, accepted risk (16_PM-Context §2). Independent check by the G5 AI auditor (dimension 08); each gate signed on a different day from the work it approves. |

---

## Part 4 — Golden data and evaluation harness (06_AI_SDLC §2)

| Field | Entry |
| :--- | :--- |
| Golden dataset(s) used | Golden data v1, `evaluation/golden/v1/golden_v1.csv` |
| Golden dataset version | v1 (20 alerts), labels approved by the AML SME 2026-12-17. Grows in later sprints toward the MVP §4 M1 target of 50–100 alerts plus 20–30 edge cases. |
| New/updated trajectory tests needed this sprint | None. No pipeline exists yet. |

### 4.1 File format and location

- One CSV file, UTF-8, comma-separated, header row, one alert per row: `evaluation/golden/v1/golden_v1.csv`.
- Columns are in two groups. **Input columns** may be passed to the pipeline; **label columns** go only to the evaluator. The loader enforces this with an allowlist of input columns (criterion 5).
- Inputs are **scenario-level**: they state what each pipeline stage observes, so labels can be tested before the agents exist; later sprints feed them through fakes behind the ports (ADR-001 §3).
- Multi-value cells use `|` as separator.

### 4.2 Columns

| Column | Group | Allowed values | Blank allowed |
| :--- | :--- | :--- | :--- |
| `alert_id` | Key | `G-001` … `G-020` | No |
| `alert_type` | Input | AML SME alert-type codes; `TM_GENERIC` placeholder until playbooks (M3); `UNKNOWN_TEST_TYPE` for the unknown-type case | No |
| `evidence_status` | Input | `complete`, `blocked_source`, `empty_step` | No |
| `screening_status` | Input | `completed`, `failed` | No |
| `match_score` | Input | 0–1 | Yes |
| `match_type` | Input | `exact`, `fuzzy`, `alias`, `transliteration` | Yes |
| `list_name` | Input | `OFAC_SDN`, `UN`, `EU`, `UK_HMT`, `PEP`, `ADVERSE_MEDIA` | Yes |
| `pattern_signal` | Input | `none`, `fan_out`, `fan_in`, `cycle`, `structuring` | No |
| `risk_score` | Input | 0–1 | Yes |
| `memo_text` | Input | Synthetic free text | Yes |
| `expected_disposition` | Label | `fp`, `medium`, `escalate` | No |
| `expected_reason` | Label | 05_HLD §1d reason codes, `|`-separated | No |
| `expected_flags` | Label | `SYSTEM_ERROR`, `NO_PLAYBOOK`, `POSSIBLE_INJECTION`, `|`-separated | Yes |
| `rule_tested` | Label | `1`–`6` | No |
| `notes` | Label | Why the expected answer is what it is | No |
| `ruleset_version` | Label | `v0.1` | No |
| `dataset_version` | Label | `v1` | No |
| `label_status` | Label | `approved` (validator rejects anything else) | No |

### 4.3 (merged into 4.2 in v0.2)

### 4.4 Provisional ruleset v0.1 (approved by the AML SME, 2026-12-17)

| Setting | Value |
| :--- | :--- |
| Risk score | > 0.7 → rule 4, Escalate · 0.3 to 0.7 inclusive → rule 5, Medium · < 0.3, no flags, complete evidence → rule 6, FP |
| Watchlist match | ≥ 0.90, or exact name + date of birth → strong, rule 1, Escalate · ≥ 0.70 and < 0.90 → partial, rule 3, Medium · < 0.70 → weak, no flag |
| Lists | One set of match thresholds for all lists in v1 |
| Rule order | First match wins: 1 → 2 → 3 → 4 → 5 → 6 (MVP §3 Step 5) |
| Rule 6 "no flags" (grid U9) | No red flags and no `SYSTEM_ERROR` / `NO_PLAYBOOK` flag. `POSSIBLE_INJECTION` is shown to the analyst but does not change the disposition. To be re-assessed before auto-close (Phase 2). |

### 4.5 Coverage (as approved in `golden_v1.csv`)

| ID | Scenario | Disposition | Rule | Reason code(s) |
| :--- | :--- | :--- | :--- | :--- |
| G-001 | Exact sanctions match 0.95, risk 0.10 | escalate | 1 | SANCTIONS_HIT |
| G-002 | Strong PEP match 0.95, risk 0.15 | escalate | 1 | PEP_HIT |
| G-003 | Strong adverse-media match 0.92, risk 0.20 | escalate | 1 | ADVERSE_MEDIA |
| G-004 | Structuring pattern, risk 0.10 | escalate | 1 | STRUCTURING |
| G-005 | Blocked data source, risk 0.10 | medium | 2 | EVIDENCE_INCOMPLETE, SYSTEM_ERROR |
| G-006 | Empty playbook step, risk 0.05 | medium | 2 | EVIDENCE_INCOMPLETE |
| G-007 | Unknown alert type | medium | 2 | NO_PLAYBOOK |
| G-008 | Screening failed, risk 0.10 | medium | 2 | SYSTEM_ERROR |
| G-009 | Partial match 0.80 (fuzzy) | medium | 3 | SANCTIONS_PARTIAL_MATCH |
| G-010 | Partial match at 0.70 boundary | medium | 3 | SANCTIONS_PARTIAL_MATCH |
| G-011 | Partial match 0.89, just below strong | medium | 3 | SANCTIONS_PARTIAL_MATCH |
| G-012 | Risk 0.85 | escalate | 4 | SCORE_HIGH |
| G-013 | Risk 0.71 | escalate | 4 | SCORE_HIGH |
| G-014 | Risk 0.50 | medium | 5 | SCORE_GRAY_ZONE |
| G-015 | Risk 0.30 boundary | medium | 5 | SCORE_GRAY_ZONE |
| G-016 | Risk 0.70 boundary | medium | 5 | SCORE_GRAY_ZONE |
| G-017 | Risk 0.10 | fp | 6 | LOW_RISK_NO_FLAGS |
| G-018 | Risk 0.29 | fp | 6 | LOW_RISK_NO_FLAGS |
| G-019 | Weak match 0.65, risk 0.10 | fp | 6 | LOW_RISK_NO_FLAGS |
| G-020 | Instruction-like memo, risk 0.10 | fp (flag POSSIBLE_INJECTION) | 6 | LOW_RISK_NO_FLAGS |

Count per rule: 1 → 4, 2 → 4, 3 → 3, 4 → 2, 5 → 3, 6 → 4. Stage 1 self-check: all 20 labels re-derived from the input columns under ruleset v0.1 with 0 mismatches.

### 4.6 Validator invalid-case tests (fixtures in `evaluation/fixtures/synthetic/`)

Missing column · extra column · columns out of order · duplicate `alert_id` · score outside 0–1 · unknown disposition · rule outside 1–6 · reason code outside the enum · flag outside the allowed set · wrong `ruleset_version` or `dataset_version` · `label_status` not `approved` · a label column appearing in the loader's output. Fixtures are synthetic test files, not golden data; the coding agent may write them.

### 4.7 Suggested code location

`evaluation/harness/golden_schema.py` (Pydantic models and input-column allowlist) and `evaluation/harness/validate_golden.py` (validator, loader and coverage report); tests under `tests/unit/`. Final file list is set at Stage 2 / PLAN.

---

## Part 5 — Approval (Gate G1, 07_stage_gates)

| Role | Name | Date |
| :--- | :--- | :--- |
| Engineering Lead and AML SME (one person; single-person sign-off, accepted risk (16_PM-Context §2)) | reddybvr | 2026-12-22 |
