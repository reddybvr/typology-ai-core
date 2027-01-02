# P1-M1-S02 — Sprint Specification

**Project:** Typology AI Core
**Template:** 17_sprint_spec_template.md (v1.0)
**Version:** 0.1
**Last updated:** 2027-01-01
**Status:** Draft — G1 not signed

Written before the coding agent sees any implementation (06_AI_SDLC §2). Any change after G1 approval is recorded in `P1-M1-S02_changelog.md` (12_sprint_changelog_template.md v2.1).

---

## Header

| Field | Entry |
| :--- | :--- |
| Sprint ID | P1-M1-S02 |
| Milestone (MVP-build §4) | M1 — Evaluation Harness First (second M1 sprint) |
| Sprint audit specification | `P1-M1-S02_spec_audit.md` |
| Comprehension grid | `P1-M1-S02_comprehension_grid.md` |
| Concurrence (MVP-build §4) | Standard |
| Prepared by / date | Strategic AI (Claude), Stage 1 — 2027-01-01 |

---

## Part 1 — Sprint scope

| Field | Entry |
| :--- | :--- |
| Sprint goal (one sentence) | Prove by automation that the coding agent can read but not change golden data, and that labels cannot reach decision code. |
| MVP feature(s) / build step(s) covered (MVP-build §3) | None directly. Closes the MVP §4 M1 exit check "coding agent can read but not change golden data" (grid U8). |
| In scope | (1) `evaluation/golden/MANIFEST.sha256`, created and committed by the AML SME. (2) Manifest check test. (3) Test that no label column exists outside the protected paths. (4) import-linter contract: nothing in `typology_core` or the two services imports `evaluation`. (5) Agent deny-list test for `.claude/settings.json`. (6) CI workflow `.github/workflows/ci.yml` running ruff, pytest and `lint-imports`. (7) Branch protection on `master` requiring the CI check. (8) CODEOWNERS populated for the controlled paths (grid D2). (9) Removal of the two unreviewed labelled files (grid D1). |
| Out of scope | Evaluation harness runner and reports (next M1 sprint; MVP §4 exit check "tests exist before coding", grid U7). Any change to golden data content. Any pipeline code (M2 onward). Code-owner review enforcement (grid D2). `.pre-commit-config.yaml` and gitleaks (repo-structure-proposal §6; not needed for the sprint goal). Dependency findings D1–D4 in repo-structure-proposal §6. |
| Dependencies on prior sprints | P1-M1-S01 (closed, G8 2026-12-31): golden data v1 and its validator, unchanged. |
| Independence | Every criterion is verified inside the sprint; the audit needs only `docs/sprints/active/P1-M1-S02/evidence/`. |

---

## Part 2 — Functional acceptance criteria

Each criterion names its evidence file, who produces it and the audit payload block it goes in (lesson P1-M1-S01-L5). Evidence files sit in `docs/sprints/active/P1-M1-S02/evidence/`. No criterion needs a separate self-check, so payload block 2.9 is "Not applicable".

| # | Criterion | How it will be verified | Evidence file (producer) → payload block |
| :--- | :--- | :--- | :--- |
| 1 | `evaluation/golden/MANIFEST.sha256` lists the SHA-256 and path of every file under `evaluation/golden/` except itself, in `sha256sum` format; the `golden_v1.csv` entry is `68550b724570d972cf708721f6ad8b707a15cac5f1ec98fcbe493a1665ebcb02`. Committed by the AML SME through a pull request, not by the coding agent. | File content; git history; PR record | `P1-M1-S02_manifest_pr.md` (AML SME) → 2.4, 2.7 |
| 2 | A test fails when any file under the golden folder is changed, added or removed without a matching manifest entry, and passes on the real folder. Cases in Part 4.2. | `pytest` | `P1-M1-S02_wbs<n>_<topic>.md` (Builder) → 2.5, 2.6 |
| 3 | A test fails if any tracked CSV outside `evaluation/golden/` and `evaluation/fixtures/synthetic/invalid_*.csv` has a label column (Part 4.1), and passes on the repository. | `pytest` | `P1-M1-S02_wbs<n>_<topic>.md` (Builder) → 2.6 |
| 4 | **No ground-truth leakage (guardrail #6):** an import-linter contract forbids `typology_core`, `typology_enclave` and `typology_relink` from importing `evaluation`. `lint-imports` passes with all five contracts; no existing contract is removed or weakened (any change recorded in the change log after CONCUR). | `lint-imports` output | `P1-M1-S02_wbs<n>_<topic>.md` (Builder) → 2.5 |
| 5 | A test fails if `.claude/settings.json` lacks any required entry: deny `Edit(/evaluation/golden/**)`, `Edit(/config/rules/**)`, `Edit(/config/playbooks/**)`, `Edit(/config/masking/**)`, `Edit(/.claude/settings.json)`, `Edit(/CLAUDE.md)`, `Read(/.env)`, `Bash(git push *)`. | `pytest` | `P1-M1-S02_wbs<n>_<topic>.md` (Builder) → 2.6 |
| 6 | `.github/workflows/ci.yml` runs on every push and pull request: `uv sync`, `ruff check`, `ruff format --check`, `pytest`, `lint-imports`. It passes on the sprint's final commit. | GitHub Actions run record (run URL, commit, result per step) | `P1-M1-S02_ci_run.md` (Engineering Lead) → 2.5, 2.13 |
| 7 | Branch protection on `master`: PR required (0 approvals) **and** the CI check from criterion 6 required before merge. | `gh api repos/reddybvr/typology-ai-core/branches/master/protection` output | `P1-M1-S02_branch_protection.md` (Engineering Lead) → 2.13 |
| 8 | `.github/CODEOWNERS` names the real owner for every controlled path it lists (no `YOUR_ORG` placeholder); code-owner review stays off (grid D2), shown as `require_code_owner_reviews: false` in criterion 7's output. | File content; criterion 7 output | Builder writes the file; Engineering Lead evidence as criterion 7 → 2.3, 2.13 |
| 9 | The two unreviewed labelled files (grid D1) are removed by the AML SME, before Session 1. | Git history; criterion 3 passes | `P1-M1-S02_manifest_pr.md` (AML SME) → 2.3, 2.7 |
| 10 | Golden data unchanged: `golden_v1.csv` SHA-256 is still the value in criterion 1. | Manifest test; validator run | `P1-M1-S02_wbs<n>_<topic>.md` (Builder) → 2.5 |
| 11 | All existing tests still pass (35 at the end of P1-M1-S01), plus the new ones. | `pytest` | `P1-M1-S02_wbs<n>_<topic>.md` (Builder) → 2.6 |

---

## Part 3 — Non-functional acceptance criteria

| Area | Criterion |
| :--- | :--- |
| Performance / latency | N/A — CI only. |
| Security | No secrets, tokens or credentials in any committed file, including `ci.yml` (no repository secrets needed). The CI workflow uses pinned major versions of official actions (e.g. `actions/checkout@v4`). |
| Security — residual risk | The deny list blocks the agent's file tools but not every shell write. The design is detect-and-block: any change to a golden file fails the manifest check (criterion 2), the agent cannot push (`Bash(git push *)` denied), and `master` will not merge while CI fails (criterion 7). Recorded, not mitigated further, in this sprint (grid U3). |
| Observability | Each WBS evidence record lists the commit, test counts and results. The CI run record gives the run URL and per-step result. No pipeline trace IDs apply. |
| Other — protected paths | `evaluation/golden/**` (including the manifest) is written only by the AML SME. `.claude/settings.json` and `CLAUDE.md` only by the Engineering Lead. The coding agent writes tests, `ci.yml`, `CODEOWNERS` and the import-linter contract. |
| Other — sprint folder | Sprint folder `docs/sprints/active/P1-M1-S02/` at G0; moves unchanged to `docs/sprints/closed/P1-M1-S02/` after G8. |
| Other — sign-off model | Single-person sign-off, accepted risk (16_PM-Context §2). Each gate sign-off carries a review note (control (2)). No coding session starts before the Session Register is committed and G2 signed (CLAUDE.md §5). |

---

## Part 4 — Golden data and evaluation harness (06_AI_SDLC §2)

| Field | Entry |
| :--- | :--- |
| Golden dataset(s) used | `evaluation/golden/v1/golden_v1.csv` — read only, content unchanged |
| Golden dataset version | v1 (ruleset v0.1) |
| New/updated trajectory tests needed this sprint | None — no agent or pipeline exists |

### 4.1 Label columns

For criterion 3, a label column is any of: `expected_disposition`, `expected_reason`, `expected_flags`, `rule_tested`, `label_status` (P1-M1-S01 spec Part 4.2). The check reads only the header row of each tracked CSV.

### 4.2 Manifest test cases

Each case runs on a **temporary copy** of the golden folder, never on `evaluation/golden/` itself.

| Case | Change to the temporary copy | Expected result |
| :--- | :--- | :--- |
| M-1 | None (real folder) | Pass |
| M-2 | One byte changed in `golden_v1.csv` | Fail, naming the file |
| M-3 | New file added, not in the manifest | Fail, naming the file |
| M-4 | A listed file removed | Fail, naming the file |
| M-5 | Manifest entry with a malformed hash | Fail |

---

## Part 5 — Approval (Gate G1, 07_stage_gates)

| Role | Name | Date |
| :--- | :--- | :--- |
| Engineering Lead and AML SME (one person; single-person sign-off, accepted risk (16_PM-Context §2)) | | |
| Review note (16_PM-Context §2, control (2)) | [What was checked and what was found] | |
