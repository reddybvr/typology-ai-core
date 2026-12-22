# Repository Structure Proposal — Typology AI Core

**Version:** 0.6
**Last updated:** 2026-12-21
**Owner:** Engineering Lead
**Status:** Implemented; merged from branch `feature-repo-structure` to `master` on 2026-12-08
**Depends on / cross-referenced by:** 03_MVP-build, 05_Typology-AI-Core-High-Level-Design-V2, 06_AI_SDLC_Development_Build_Phase, 07_stage_gates_and_remediation, 16_PM-Context, ADR-001

---

## 1. Purpose

The repository layout is itself a control. It keeps the deterministic core (routing, state, audit) separate from anything that calls a model or an outside system; keeps raw-PII code (Secure Enclave, re-link service) out of the agents' import space; protects golden data and versioned configuration from the coding agent; and gives every sprint one place for its evidence. Each change below names the guardrail or control it supports.

## 2. Current state (before the review, 2026-11-17)

```
typology-ai-core/
├── .claude/  .clauderules  .venv/  .vscode/
├── config/  docs/  examples/  notebooks/  scripts/
├── evaluation/ (datasets/, README.md, runEvals.py)
├── src/ (adapters/, core/)
├── tests/ (integration/, security/, unit/)
└── .env.example  .gitignore  pyproject.toml  README.md  requirements.txt
```

## 3. Target tree (implemented)

Folders only, three levels deep, as of 2026-11-26 (`tree -a -d -L 3`, excluding `.venv`, `.git`, caches and build metadata). Key files at the root: `CLAUDE.md`, `pyproject.toml`, `.env.example`, `.gitignore`, `README.md`; `.claude/settings.json`; `.github/CODEOWNERS` and `pull_request_template.md`; `evaluation/thresholds.yaml`.

```
.
├── .claude
│   └── skills
│       └── sprint-start
├── .github
│   └── workflows
├── .vscode
├── config
│   ├── environments
│   ├── masking
│   ├── playbooks
│   ├── prompts
│   ├── rules
│   ├── schemas
│   └── templates
│       └── narrative
├── db
│   ├── migrations
│   └── roles
├── docs
│   ├── adr
│   ├── auditor
│   ├── code_builder
│   ├── pm
│   ├── scrum_planner
│   └── sprints
│       ├── backlog
│       ├── active
│       │   └── P1-M1-S01
│       │       └── evidence
│       └── closed
├── evaluation
│   ├── fixtures
│   │   └── synthetic
│   ├── golden
│   │   └── v1
│   ├── harness
│   └── reports
├── infra
│   └── policies
│       ├── kms
│       └── network
├── notebooks
├── scripts
├── services
│   ├── enclave
│   │   ├── src
│   │   └── tests
│   └── relink
│       ├── src
│       └── tests
├── src
│   └── typology_core
│       ├── adapters
│       ├── agents
│       ├── audit
│       ├── batch
│       ├── config
│       ├── domain
│       ├── orchestration
│       └── ports
└── tests
    ├── architecture
    ├── compliance
    ├── contract
    ├── e2e
    ├── integration
    ├── security
    └── unit
```

Not shown (generated, git-ignored): `.import_linter_cache/` and `src/*.egg-info/`.

## 4. Changes and rationale

| # | Path | Change | Rationale | Control / source |
|---|---|---|---|---|
| 1 | `src/core/` → `src/typology_core/*` | Split into domain, orchestration, agents, audit, batch, config | Keep routing free of model code | Guardrails #1, #7 |
| 2 | `src/typology_core/ports/` | Added | Hexagonal boundary; agents depend on interfaces | 05_HLD §2a–2c; ADR-001 |
| 3 | `services/enclave`, `services/relink` | Added as separate packages, same repo | Raw PII and decryption isolated from agents | Guardrail #4; 05_HLD §5 |
| 4 | `evaluation/datasets/` → `evaluation/golden/v1/` | Renamed, versioned, protected | Coding agent reads but never changes golden data | Guardrail #6; 03_MVP-build §4 M1 |
| 5 | `evaluation/runEvals.py` → `evaluation/harness/run_evals.py` + `thresholds.yaml` | Moved | Golden-data version recorded on every run | 06_AI_SDLC §2 |
| 6 | `tests/{architecture, contract, compliance, e2e}` | Added | Layer rules, write allowlist and mandatory controls tested | 07_stage_gates mandatory controls |
| 7 | `CLAUDE.md`, `.claude/settings.json` | Replaced `.clauderules` | One source of agent instructions; protected paths | 06_AI_SDLC §3–§4 |
| 8 | `requirements.txt` | Removed; `pyproject.toml` only | One dependency list | Re-run reproducibility |
| 9 | `notebooks/` | nbstripout filter + CI check | No data or labels in committed outputs | Guardrails #4, #6 |
| 10 | `examples/` | Removed (L1) | No stated purpose | — |
| 11 | `config/*` | Versioned subfolders | Every version stamped on decisions | 05_HLD §1a |
| 12 | `db/{migrations, roles}` | Added | Reproducible tables; append-only rights | 05_HLD §3a |
| 13 | `docs/sprints/<backlog|active|closed>/<SprintID>/evidence/` | Added; sole evidence location; status folders added 2026-12-20; kept under `docs/` (corrected 2026-12-21) | One place for audit evidence | 06_AI_SDLC §6 |
| 14 | `.github/CODEOWNERS`, PR template | Added | Maker-checker on controlled paths | 06_AI_SDLC §3 (Elevated) |
| 15 | `scripts/` | Developer tools only; batch job in `src/typology_core/batch/` via `typology-batch` (L2) | Production entry point tested and linted | 03_MVP-build §2 |
| 16 | `pyproject.toml` `[tool.importlinter]` | Four layer contracts | Layer rules enforced in CI | CLAUDE.md §3; ADR-001 |
| 17 | `docs/prompts`, `docs/archive`, `docs/scriptsdocs` | Removed (S2, S3, S5) | One location each for prompts | 06_AI_SDLC §6 |

## 5. Decisions

- **Typing approach:** ADR-001 (Proposed; G1 approval pending reviewer).
- **Long-term retention:** ADR-002 (Proposed; retention period pending Compliance).
- **Enclave in the same repository for the MVP:** separate package, own dependencies, import-linter contract, Security Engineer in CODEOWNERS; revisit before production.
- **Zero raw PII downstream:** every evidence field masked unless listed in `config/masking/v1.yaml` (mandatory control, 07_stage_gates).
- **Sprint ID (2026-12-20):** `P<phase>-M<milestone>-S<sprint>`, e.g. `P1-M1-S01` (06_AI_SDLC header).
- **Sprint folders (2026-12-20, path corrected 2026-12-21):** Sprint folders: ready backlog items move from `docs/sprints/backlog/` into `docs/sprints/active/<SprintID>/` at G0; the whole sprint folder moves unchanged to `docs/sprints/closed/<SprintID>/` after G8. Audit reports cite evidence paths relative to the sprint folder (e.g. `P1-M1-S01/evidence/P1-M1-S01_pii_review.md`), so they stay valid after the move.
- **Default branch:** `master` (earlier drafts said `main`). Branch protection, CODEOWNERS reviews and CI apply to `master`.

## 6. Open items

- `.pre-commit-config.yaml` (gitleaks, nbstripout, ruff) and `ci.yml`.
- Golden-data `MANIFEST.sha256` checked in CI.
- CODEOWNERS team names.
- Dependency findings D1–D4 (langgraph conflict, out-of-scope packages, package name — still `agentic-ai-project`, rename to `typology-ai-core` — and langchain).
- One PostgreSQL driver or two.
