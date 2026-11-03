---
title: Tech Stack
created: 2026-11-02
tags:
  - system
  - luau
  - stack
type: system
status: active
---

# Tech Stack

## TL;DR
- Approved languages, frameworks, tooling and platforms; ✅ = must stay compatible, 🟡 = planned.
- Defines DataStore schema `PlayerProgression_v1` and schema rules.

The approved languages, tools, platforms and data schemas. Code must stay compatible with everything marked ✅. Anything marked 🟡 is planned, so ask before relying on it.

## 1. Languages
| Language | Where | Rules |
|---|---|---|
| ✅ **Luau** (`--!strict`) | All game code in `src/` | [[CLAUDE#1. Language: Strict Luau only]]; class pattern from the `Templates/*.luau` boilerplates |
| ✅ JSON | `default.project.json` | Rojo project format |
| ✅ JavaScript (Node) | `System/tools/` vault tooling only | Never shipped to the game |
| ✅ Markdown + Mermaid | Docs, design, diagrams | Wikilinks ([[CLAUDE#4. Markdown & Documentation]]), [[Mermaid-Guidelines]] |

No TypeScript (roblox-ts), no plain Lua 5.x and no other languages in `src/`.

## 2. Engine & Frameworks
| Layer | Choice | Status |
|---|---|---|
| Engine | Roblox (server-authoritative) | ✅ |
| Architecture | Our own Services/Controllers + Runtime bootstrap ([[Luau-Architecture]]); no Knit or other frameworks | ✅ |
| Cleanup | `src/shared/Maid.luau` ([[Memory-Management]]) | ✅ |
| Networking | Native `RemoteEvent` / `RemoteFunction` in `ReplicatedStorage.Remotes` ([[Security-Standards]]) | ✅ |
| Persistence | Native `DataStoreService` with our own session lock ([[DataStore-Protocol]]); no ProfileService/ProfileStore | ✅ |
| Cross-server state | `MemoryStoreService` (market listings, matchmaking queue) | 🟡 |
| Third-party libraries | None yet; any added must be documented in `References/Libraries/` | — |

## 3. Tooling
| Tool | Purpose | Status |
|---|---|---|
| Roblox Studio | Build, test, publish | ✅ |
| Rojo | Sync `src/` ↔ Studio via `default.project.json` | ✅ 7.7.1 (`rokit.toml`) |
| luau-lsp / luau-analyze | Type and syntax checks ([[Validation-Loop]], [[Luau-Language-Server]]) | ✅ luau-lsp 1.70.1 |
| selene | Lint (`selene.toml`, `std = "roblox"`) | ✅ 0.32.0 |
| Jest-Lua | Unit tests ([[Testing/TDD-Standards]], [[Decisions/ADR-001-Unit-Test-Framework]]) | ✅ 3.10.0 installed (`DevPackages/`) |
| Wally | Package manager for Jest-Lua dev-deps (`wally.toml`) | ✅ 0.3.2 |
| Rokit | Toolchain manager for the above | ✅ 1.2.0 (`rokit.toml`) |
| Git | Local snapshots ([[Git-Automation]]) | ✅ repo on `main` |
| Obsidian | Design docs, State, Bases dashboard (`Vault-Dashboard.base`) | ✅ |
| MCP: Roblox_Studio | Live Studio inspection, Luau execution, playtesting ([[Studio-MCP-Runbook]]) | ✅ connected |
| MCP: ForgeGUI | Generated 3D, UI, audio assets ([[Naming-Conventions]]) | ✅ connected |

## 4. Target Platforms
| Platform | Input | Notes |
|---|---|---|
| PC (Windows/Mac) | Keyboard + mouse | Main development target |
| Mobile (iOS/Android) | Touch | UI must fit safe areas; `ContextActionService` buttons for key binds |
| Console (Xbox/PlayStation) | Gamepad | Every action needs a gamepad binding; no hover-only UI |

The design assumes cross-platform play ([[Game-Overview]]). Never bind an action to one input type only.

## 5. Data Schemas
### 5.1 DataStore `PlayerProgression_v1`
Key `player_<UserId>`. Owner: `ProgressionService` (moving to a `DataService` per T-021).
```lua
type Envelope = {           -- 🟡 per DataStore-Protocol (session lock); current code saves Profile directly
	lock: { jobId: string, time: number }?,
	data: Profile,
}
type Profile = {            -- ✅ current (src/server/Services/ProgressionService.luau)
	version: number,        -- schema version, currently 1
	islandTier: number,     -- 1–5, Island-Tiers
	playerLevel: number,    -- ≥ 1, Player-Level
	reputation: number,     -- highest faction rank (per-faction map 🟡)
	wallet: { Scrap: number, Aether: number, CrewTokens: number, BlueprintFragments: number, Reputation: number },
	materials: { [string]: number }, -- material id → count
}
```
> [!warning] Known schema issues
> - Reputation is stored twice (`reputation` and `wallet.Reputation`). The GDD makes reputation per faction. Settle on a `reputation: { [factionId]: number }` map at `version = 2`.
> - Aether is a paid currency. Its balance should come from purchase receipts (`ProcessReceipt`), never only from this profile.

### 5.2 Planned 🟡
| Store | Type | Contents |
|---|---|---|
| `CrewData_v1` | DataStore | Crew island tier, members, decor |
| `Purchases_v1` | DataStore | Processed receipt IDs (`ProcessReceipt` idempotency) |
| `Market` | MemoryStore SortedMap | Active listings, 7-day price averages ([[Player-Market]]) |
| `Matchmaking` | MemoryStore Queue | Quick-crew queue ([[Crew-Formation-and-Matchmaking]]) |

### 5.3 Schema Rules
- Every store name ends in `_v<N>`. Breaking changes bump the profile `version` and add a migration step in the sanitize-on-load code.
- Schemas change **here first**, then in code.

---

## Related
- [[Luau-Architecture]] · [[DataStore-Protocol]] · [[Security-Standards]] · [[Validation-Loop]]
- [[Agent-Core-Directives]] · [[Master-Index]]

## LihFolk References
- [[External Tooling - Rojo Wally Selene StyLua]]
- [[Luau Type System and Strict Mode]]
- [[Data Schema Design and Migrations]]
