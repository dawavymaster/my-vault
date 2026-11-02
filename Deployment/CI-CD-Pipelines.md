---
title: CI/CD Pipelines
created: 2026-11-02
type: system
status: draft
tags:
  - system
  - deployment
  - ci
---

# CI/CD Pipelines

## TL;DR
- Envs: dev (local Studio, Rojo sync) → staging (merge to `main`) → prod (tag `v*` + manual approval).
- Build with Rokit + `rojo build`; blocking checks: selene, luau-lsp, Jest-Lua.
- Status `draft` until the toolchain is confirmed in [[System/Tech-Stack]].

Build, test and release workflow for the Roblox place. Status is `draft`: Rojo, Rokit, selene, luau-lsp, Jest-Lua and Git are still 🟡 in [[System/Tech-Stack#3. Tooling]]. Pipeline config starts from `Deployment/Pipeline-Template.yml`.

## 1. Environments
| Env | Place | Trigger |
|---|---|---|
| dev | Local Studio | Every save (Rojo sync) |
| staging | Private test place | Merge to `main` |
| prod | Live place | Git tag `v*` + manual approval |

## 2. Build
1. Install toolchain with Rokit (`rokit install`) from the pinned `rokit.toml`.
2. Rojo build: `rojo build default.project.json -o build/game.rbxl`.
3. Tests are built from a separate test project (`test.project.json`) that adds `tests/` → `ServerStorage.Tests` ([[Testing/TDD-Standards]]).

## 3. Test (blocking)
1. **Format/lint:** `selene src` (zero errors).
2. **Type check:** `luau-lsp analyze --definitions=globalTypes.d.luau src` (strict, zero errors) ([[Workflows/Validation-Loop]]).
3. **Unit tests:** Jest-Lua via Open Cloud Luau Execution against the staging place (or `run-in-roblox` locally); all pass, coverage per [[Testing/TDD-Standards#4. Coverage Expectations]].
4. **Security scan:** grep diff for secrets ([[System/Security-Policy#2. No Hardcoded Secrets]]).
5. Any failure stops the pipeline.

## 4. Release
1. **Staging:** publish `build/game.rbxl` to the staging place via Open Cloud Place Publishing API (`ROBLOX_API_KEY` from CI secrets).
2. Run [[QA/Playtest-Checklist]] on staging; check [[System/Performance-Budgets]].
3. **Prod:** tag `vX.Y.Z` → manual approval → publish to prod place.
4. Record release in `CHANGELOG.md`; DataStore schema changes need a version bump + migration ([[System/Tech-Stack#5. Data Schemas]]).

## 5. Rollback
- Restore the previous version in Creator Hub (Place → Version History) or republish the previous tag's build.
- Never roll back across a DataStore schema migration without a down-migration plan.

## 6. Secrets
| Secret | Stored in | Scope |
|---|---|---|
| `ROBLOX_API_KEY` | CI secret store | Place publishing + Luau execution, staging/prod places only |
| `STAGING_PLACE_ID`, `PROD_PLACE_ID` | CI variables | Not secret |

Never echo secrets in CI logs ([[System/Security-Policy]]).

## Related
- [[Workflows/Git-Automation]] · [[Workflows/Validation-Loop]] · [[Decisions/ADR-001-Unit-Test-Framework]]

## LihFolk References
- [[Build Test and Release Pipeline]]
- [[Code Pipeline - Rojo Git and CI]]
- [[Release Process and Rollbacks]]
