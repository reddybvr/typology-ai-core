# ADR-002 — Long-term compact decision record

**Version:** 0.2 (draft)
**Last updated:** 2026-11-22
**Owner:** PM + Compliance
**Status:** Proposed — decision recorded in 16_PM-Context.md §2 (resolved 2026-11-17); retention period to be pinned by Compliance ✏️
**Related:** 16_PM-Context.md §2, §1.6; 05_Typology-AI-Core-High-Level-Design-V2.md §3a, §3e; 03_MVP-build.md §5; 02_Project-Initiation.md §8, §9

---

## 1. Context

Phase 1 keeps full-detail records (evidence, traces, checkpoints, decision rows) for 90 days in PostgreSQL (05_HLD §3a; 03_MVP-build §3 Step 1). After that window, nothing remains to answer "what did the system recommend for this alert, and why?" — a question a regulator, auditor or MRM reviewer can ask long after the alert was worked.

16_PM-Context §2 resolved this on 2026-11-17: keep a compact, append-only decision record (about 2–5 KB per alert) for 5–7 years. BSA record-keeping generally requires 5 years.

## 2. Decision

| Item | Decision |
|---|---|
| What is kept | One compact record per decision, containing the 05_HLD §3e list: evidence_refs, evidence_hash, risk_score, ruleset_version and all other versions, red_flags, routing_decision, rule_fired, narrative, record_hash. ✏️ Confirm with Compliance whether `flags` and `alert_id`/`batch_id` are added. |
| Where | PostgreSQL, in a separate table `decision_records_compact`, **not** in `alert_decisions` (which is purged with the full detail after 90 days). |
| From when | From Phase 1 onward (every decision the system makes). ✏️ Confirm. |
| How long | **✏️ One number, set by Compliance** (within 5–7 years). Stored as configuration `retention.compact_record_years` and recorded on each row. |
| Immutability | Append-only: the application role may INSERT and SELECT only. `record_hash` makes any later change detectable (05_HLD §3a). |
| Deletion | Only by a separate retention job running under its own database role, after the retention period; each deletion run logged. |
| PII | Contains no raw PII (guardrail #4). Identity only via `customer_link_token`; the narrative is generated from masked evidence. The table is included in the automated PII scan. |

## 3. Consequences

**Positive**
- Any alert's recommendation, rule fired and versions can be reconstructed for the whole retention period.
- Supports the PM-Context §2 resolution and the BSA five-year record-keeping expectation.

**Costs / work created**
- New database migration for `decision_records_compact` and a `retention_purge` role (db/migrations, db/roles).
- Purge job for full-detail records must exclude this table; a separate job handles expiry of compact records.
- PII scan scope extended to this table.
- Storage: about 2–5 KB per alert, kept for the retention period.

**Documents to update (propagation, PM-Context §0)**
- 05_HLD §3a and §3e: replace "pending confirmation" notes with this decision.
- 16_PM-Context §1.6 "Retention" row: replace "Long-term retention reviewed before production".
- 03_MVP-build §5: clarify that only full-detail records are limited to 90 days.
- 04_Project-Playbook §6 and Q&A Pillar 2; 01_Project-Charter §11; 02_Project-Initiation §8 and §9 (gate 6).

## 4. Alternatives considered

| Alternative | Why not |
|---|---|
| Keep full detail for 5–7 years | Large storage; keeps evidence payloads and traces far longer than needed; widens the data-protection footprint. |
| S3 Glacier with Object Lock (05_HLD §3e) | Phase 2 design; Phase 1 is PostgreSQL only (system_context.md, "Tech stack"). Can be revisited in Phase 2. |
| Decide later, before production | Leaves Phase 1 decisions unreconstructable after 90 days, including those used in validation on real alerts. |

## 5. Open points ✏️

- Compliance to pin the retention period (one number).
- Confirm the record applies from Phase 1 onward.
- Confirm the field list (§2, first row).

## 6. Approval

| Role | Name | Date |
|---|---|---|
| PM | | |
| Compliance | | |
