# P1-M1-S01 — Golden data v1 pull request

- PR: https://github.com/reddybvr/typology-ai-core/pull/3
- Title: P1-S01: golden data v1 + single-person sign-off accepted risk
- Branch: `feature-repo-structure` → `develop`
- Merged: 2026-12-19T19:13:56Z · Merge commit: `5baaceefb7ba2594e566a32aa35edd156ae2c801`
- Approvals: 0 (branch protection: PR required, 0 approvals; accepted risk, `16_PM-Context.md` §2)
- Includes commit `ba0728d` (golden data v1, P1-M1-S01 sprint documents, pre-rename) and commit `68aa7fc` (single-person sign-off accepted-risk decision)
- File: `evaluation/golden/v1/golden_v1.csv` (20 alerts, ruleset v0.1, labels approved by AML SME 2026-12-17)
- Note: at the time of this PR the file's actual path was `evaluation/golden_v1/v1/`, not `evaluation/golden/v1/` as spec Part 4.1 names it (open finding P1-M1-S01-F01, not resolved by this PR). Resolved separately on 2026-12-21: the AML SME moved and committed the file to `evaluation/golden/v1/golden_v1.csv` (commit `6d1550f`), closing F01.

## PR #4 — promotion to `master`

- PR: https://github.com/reddybvr/typology-ai-core/pull/4
- Title: Promote golden data v1 + sprint docs to master
- Branch: `feature-repo-structure` → `master`
- Merged: 2026-12-22T17:49:26Z · Merge commit: `db8c8f6a81b50bef55093cc9896e8eadbdc584bc`
- Approvals: 0 (branch protection on `master` updated 2026-12-22 to `required_approving_review_count: 0`, `require_code_owner_reviews: false`, matching the documented accepted-risk policy, `16_PM-Context.md` §2 — the setting had not actually been applied before this)
- Includes the golden-data move (`6d1550f`) and the pre-G1 document alignment (`67eb357`), among other commits
- Confirmed on `master` after merge: `evaluation/golden/v1/golden_v1.csv` present

**Resolves:** P1-M1-S01-F02 (Security — golden data committed directly to branch without PR). The PR record above is the evidence for audit payload block 2.7.
