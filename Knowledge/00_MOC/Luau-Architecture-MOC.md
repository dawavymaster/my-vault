---
title: "MOC: Luau Architecture (Driftwrights code)"
created: "2026-11-03"
type: reference
status: active
up: "[[Roblox-Dev-Hub]]"
tags:
  - roblox
  - moc
  - luau
  - architecture
---

# MOC: Luau Architecture (Driftwrights code)

## TL;DR
- Hub for **this game's own code**: standards → modules → tests. Generic Luau topics live in [[MOC-Luau-Core]].
- Pattern: one `Runtime` script per side boots Services (server) / Controllers (client) via `Init` then `Start` ([[System/Luau-Architecture]]).
- Every remote is declared once in `src/shared/Remotes.luau`; the human-readable table is [[Remote-Registry]].
- New module? Follow [[System/Workflow-Rules#10. Engineering Pre-Flight Check]] and document it with `Templates/Luau-Module-Note-Template.md`.

## Standards
- [[System/Luau-Architecture]]: Services, Controllers, lifecycle, folders.
- [[System/Security-Standards]] · [[System/Memory-Management]] · [[System/DataStore-Protocol]]
- [[System/Error-Handling-Protocols]] · [[System/Performance-Budgets]] · [[System/Tech-Stack]]
- [[Testing/TDD-Standards]] · [[Decisions/ADR-001-Unit-Test-Framework]]

## Modules
| Module | Side | Role | Spec |
|---|---|---|---|
| `src/server/Runtime.server.luau` | server | Boots all Services | — |
| `src/client/Runtime.client.luau` | client | Boots all Controllers | — |
| `src/server/Services/ProgressionService.luau` | server | Tier unlocks, progression saves | `tests/server/Services/ProgressionService.spec.luau` |
| `src/client/Controllers/CrewController.luau` | client | Crew invites, crew state UI | `tests/client/Controllers/CrewController.spec.luau` |
| `src/shared/EconomyManager.luau` | shared | Currencies, prices, materials | `tests/shared/EconomyManager.spec.luau` |
| `src/shared/Remotes.luau` | shared | Remote name/kind/direction registry | `tests/shared/Remotes.spec.luau` |
| `src/shared/ErrorCodes.luau` | shared | `<DOMAIN>_<NNN>` error codes | `tests/shared/ErrorCodes.spec.luau` |
| `src/shared/Logger.luau` | shared | Throttled structured logging | `tests/shared/Logger.spec.luau` |
| `src/shared/Maid.luau` | shared | Cleanup of connections/instances/threads | `tests/shared/Maid.spec.luau` |

Test doubles: `tests/mocks/FakeDataStore.luau`, `tests/mocks/FakePlayer.luau`.

## Boilerplates
- `Templates/Luau-Service-Boilerplate.luau` · `Templates/Luau-Controller-Boilerplate.luau`

## Design Sources (GDD → code)
- [[GDD/Core-Loop/Multi-Tier-Progression]] → ProgressionService
- [[GDD/Core-Loop/Crew-Roles]] · [[GDD/Core-Loop/Crew-Formation-and-Matchmaking]] → CrewController
- [[GDD/Core-Loop/Economy]] · [[GDD/Core-Loop/Currencies-and-Resources]] → EconomyManager

## Related
- Parent: [[Roblox-Dev-Hub]] · Sibling: [[Blender-Roblox-Pipeline-MOC]] · Workflow: [[Workflows/Validation-Loop]]
