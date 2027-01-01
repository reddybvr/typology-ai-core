# P1-M1-S01 — AML SME Label Self-Check Record

**Scope:** `evaluation/golden/v1/golden_v1.csv` (20 rows, G-001 to G-020), every `expected_disposition` and `rule_tested` value, re-checked against Ruleset v0.1 (`P1-M1-S01_spec.md` Part 4.4; six rules, first-match-wins order)
**Reviewer:** reddybvr (PM / Engineering Lead and AML SME — single-person sign-off, accepted risk, `16_PM-Context.md` §2)
**Self-check date:** 2026-12-28
**Authoring date (for comparison):** 2026-12-17 (labels drafted and originally approved; comprehension grid U4, U7)

## Why this record exists

Spec acceptance criterion 6 (`P1-M1-S01_spec.md` Part 2, criterion 6) requires every label to match Ruleset v0.1 under the six-rule, first-match-wins order, verified by **both**:
1. the G5 auditor's independent re-derivation (spec audit dimension 08), and
2. an AML SME self-check recorded on a different day from authoring.

Leg 1 was done (G5 audit report, 2026-12-26, dimension 08: 20/20 match). Leg 2 had not been: the comprehension grid's U7 row records the only self-check as happening on 2026-12-17, the same day as authoring, not a separate day as the criterion requires. This was disclosed as a gap in the audit payload (block 2.9) rather than fabricated. The first G5 audit report (2026-12-26) did not raise this; after the PM queried criterion 6, the auditor issued a corrected report adding finding **P1-M1-S01-F05** (High). This record closes that gap.

## What was checked

Each row re-derived independently from its input columns (`match_score`, `match_type`, `list_name`, `pattern_signal`, `evidence_status`, `screening_status`, `alert_type`, `risk_score`) against Ruleset v0.1, without reading the `expected_disposition` / `rule_tested` columns first, then compared to the labelled values.

| ID | Key Inputs | Re-derived Disposition | Re-derived Rule | Labelled Disposition | Labelled Rule | Match |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| G-001 | match_score 0.95 (OFAC_SDN) | escalate | 1 | escalate | 1 | Match |
| G-002 | match_score 0.95 (PEP) | escalate | 1 | escalate | 1 | Match |
| G-003 | match_score 0.92 (ADVERSE_MEDIA) | escalate | 1 | escalate | 1 | Match |
| G-004 | pattern_signal structuring | escalate | 1 | escalate | 1 | Match |
| G-005 | evidence_status blocked_source | medium | 2 | medium | 2 | Match |
| G-006 | evidence_status empty_step | medium | 2 | medium | 2 | Match |
| G-007 | alert_type UNKNOWN_TEST_TYPE | medium | 2 | medium | 2 | Match |
| G-008 | screening_status failed | medium | 2 | medium | 2 | Match |
| G-009 | match_score 0.80 | medium | 3 | medium | 3 | Match |
| G-010 | match_score 0.70 (lower boundary) | medium | 3 | medium | 3 | Match |
| G-011 | match_score 0.89 (just below 0.90) | medium | 3 | medium | 3 | Match |
| G-012 | risk_score 0.85 | escalate | 4 | escalate | 4 | Match |
| G-013 | risk_score 0.71 (just above 0.7) | escalate | 4 | escalate | 4 | Match |
| G-014 | risk_score 0.50 | medium | 5 | medium | 5 | Match |
| G-015 | risk_score 0.30 (lower boundary) | medium | 5 | medium | 5 | Match |
| G-016 | risk_score 0.70 (upper boundary) | medium | 5 | medium | 5 | Match |
| G-017 | risk_score 0.10, no flags | fp | 6 | fp | 6 | Match |
| G-018 | risk_score 0.29 (just below 0.3) | fp | 6 | fp | 6 | Match |
| G-019 | match_score 0.65 (weak, no flag), risk_score 0.10 | fp | 6 | fp | 6 | Match |
| G-020 | risk_score 0.10, `POSSIBLE_INJECTION` (does not block FP, U9 decision B) | fp | 6 | fp | 6 | Match |

## Result

20 of 20 rows checked. **0 discrepancies found.** Every label matches Ruleset v0.1 under the first-match-wins order, independently confirming the G5 auditor's dimension 08 re-derivation (2026-12-26).

## Sign-off

| Role | Name | Date |
| :--- | :--- | :--- |
| AML SME / Engineering Lead (single-person sign-off, accepted risk, 16_PM-Context §2) | reddybvr | 2026-12-28 |

**Resolves:** P1-M1-S01-F05 (G5 audit report finding — spec criterion 6, AML SME self-check not recorded on a different day from authoring). This record, dated 2026-12-28, is more than one day after the 2026-12-17 authoring date. This record is the evidence for a future audit payload block 2.9 update.
