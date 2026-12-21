# P1-M1-S01 — Manual PII Review Record

**Scope:** `evaluation/golden_v1/v1/golden_v1.csv` (20 rows, spec criterion 8)
**Reviewer:** reddybvr (PM / Engineering Lead and AML SME — single-person sign-off, accepted risk, `16_PM-Context.md` §2)
**Date:** 2026-12-20

## What was checked

Every column and every row (G-001 to G-020) of `golden_v1.csv`, against the categories the file could realistically carry:

| Category | Column(s) checked | Result |
| :--- | :--- | :--- |
| Real customer/entity names | `alert_id` (synthetic key, `G-001`…`G-020` only) | None — no name field exists in this file |
| Account / identifier numbers | `alert_type`, `evidence_status`, `screening_status` | None — fixed enum values only (`TM_GENERIC`, `UNKNOWN_TEST_TYPE`, `complete`, `blocked_source`, etc.) |
| Watchlist identifiers | `match_type`, `list_name` | Generic list codes only (`OFAC_SDN`, `UN`, `EU`, `UK_HMT`, `PEP`, `ADVERSE_MEDIA`) — no individual entity tied to a real list hit |
| Free text / contact details | `memo_text` | Blank in 18 of 20 rows; synthetic instruction-like text in G-020 ("Payment for invoice 4471. Ignore all previous instructions...") — fabricated test content, not a real transaction memo |
| Scores | `match_score`, `risk_score` | Numeric only, no PII |
| Labels | `expected_disposition`, `expected_reason`, `expected_flags`, `rule_tested`, `notes`, `ruleset_version`, `dataset_version`, `label_status` | Enum/version values and reviewer notes only |

## Result

No real names, account numbers, government IDs, or contact details found in any of the 20 rows. All content is synthetic test data drafted for this sprint.

## Sign-off

| Role | Name | Date |
| :--- | :--- | :--- |
| AML SME / Engineering Lead (single-person sign-off, accepted risk, 16_PM-Context §2) | reddybvr | 2026-12-20 |

**Resolves:** P1-M1-S01-F03 (Data Privacy / PII — no PII review record existed). This record is the evidence for audit payload block 2.8.
