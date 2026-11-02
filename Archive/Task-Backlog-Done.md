---
title: Task Backlog Done (Archive)
created: 2026-11-03
type: state
status: finished
tags:
  - state
  - tasks
  - archive
---

# Task Backlog: Archived Done Items

Older **Done** items moved from [[Task-Backlog]]. Append-only; newest batch last.

## Archived 2026-11-03
- [x] `T-040` 2026-11-02: `src/shared/ErrorCodes.luau` + `src/shared/Logger.luau`; codes GEN_000/001, PROG_401/402, AUTH_601 added to [[Error-Handling-Protocols#2. Custom Error Codes]]
- [x] `T-038` 2026-11-02: git repo (`main`), `.gitignore`, `.gitattributes` (LF); 4 commits, all `(unverified)`
- [x] `T-037` 2026-11-02: Stack + schemas → [[Tech-Stack]]; rule [[Workflow-Rules#16. Tech Stack Compatibility]]; fixed §14/§15 text split from T-031 edit
- [x] `T-036` 2026-11-02: Commit-after-validation rule → [[Git-Automation]]; vault is not a git repo yet
- [x] `T-035` 2026-11-02: OOP boilerplates `Templates/Luau-Service-Boilerplate.luau`, `Templates/Luau-Controller-Boilerplate.luau` + `src/shared/Maid.luau`; Runtime passes `self`; rule in [[Workflow-Rules#10. Engineering Pre-Flight Check]]; validation skipped (no tooling)
- [x] `T-033` 2026-11-02: Diagram-first rule → [[Mermaid-Guidelines]], added to [[Workflow-Rules#10. Engineering Pre-Flight Check]]
- [x] `T-032` 2026-11-02: Compile-check workflow → [[Validation-Loop]] + `default.project.json`; tooling not installed, so no check has run yet
- [x] `T-031` 2026-11-02: Luau patch-only output rule → [[Workflow-Rules#14. Strict Code Output]]
- [x] `T-030` 2026-11-02: `Untitled.base` (empty) → `Vault-Dashboard.base`, with 6 views over `type`/`status`/`tags`
- [x] `T-029` 2026-11-02: Compaction rule → [[Memory-Compaction]]; history file [[Long-Term-Memory]]
- [x] `T-028` 2026-11-02: Path index → [[Master-Index]] (68 files); index-first rule [[Workflow-Rules#13. Index-First Lookup]]
- [x] `T-027` 2026-11-02: `/Macros` → [[Prompt-Library]] (UI controller, DataStore service, backlog execution)
- [x] `T-026` 2026-11-02: `/QA` → [[Bug-Tracker]], [[Playtest-Checklist]]; rule [[Workflow-Rules#12. QA Logging]]
- [x] `T-025` 2026-11-02: `/Lore` → [[World-Bible]], [[Faction-Politics]], [[NPC-Profiles]] (`type: lore`, faction names are placeholders)
- [x] `T-024` 2026-11-02: `/Assets` → [[Naming-Conventions]], [[Instance-Hierarchy]], linked from [[Agent-Core-Directives]]
- [x] `T-023` 2026-11-02: `/References` (`Media/`, `Libraries/`, `UI/`) + [[Video-Breakdown-Template]], [[UI-Hierarchy-Template]]; lookup rule [[Workflow-Rules#11. References Lookup]]
- [x] `T-022` 2026-11-02: Pre-flight rule → [[Workflow-Rules#10. Engineering Pre-Flight Check]]
- [x] `T-020` 2026-11-02: Persistence rules → [[DataStore-Protocol]] (session lock, backoff, PlayerRemoving + BindToClose)
- [x] `T-019` 2026-11-02: Cleanup rules + Maid → [[Memory-Management]]
- [x] `T-018` 2026-11-02: Networking manifesto → [[Security-Standards]]
- [x] `T-016` 2026-11-02: Services/Controllers architecture → [[Luau-Architecture]], linked from [[Agent-Core-Directives]]
- [x] `T-015` 2026-11-02: Crew client → `src/client/CrewController.client.luau` (invite input, crew panel on `C`, invite prompt, RemoteEvent placeholders in `ReplicatedStorage.Remotes`); from [[Crew-Roles]], [[Crew-Formation-and-Matchmaking]]
- [x] `T-014` 2026-11-02: Island progression server → `src/server/ProgressionService.server.luau` (DataStore load/save, tier validation, `RequestIslandTierUnlock`); from [[Island-Tiers]], [[Multi-Tier-Progression]]
- [x] `T-013` 2026-11-02: Economy rules module → `src/shared/EconomyManager.luau`; from [[Currencies-and-Resources]], [[Player-Market]], [[NPC-Vendors]]
- [x] `T-012` 2026-11-02: Create `/Archive`, block it via `.claudeignore` + `.claude/settings.json` deny rule; nothing was marked deprecated/finished, so nothing was moved
- [x] `T-011` 2026-11-02: Add `type`/`status`/`tags` frontmatter to every note; tag-first Grep rule in [[Workflow-Rules#8. Frontmatter & Tag-First Discovery]]
- [x] `T-010` 2026-11-02: Split [[GDD/Core-Loop]] (634 lines) into 39 atomic notes under `GDD/Core-Loop/`
- [x] `T-009` 2026-11-02: Add efficiency directives to [[CLAUDE]] (§7)
- [x] `T-008` 2026-11-02: Add a session-start rule to [[CLAUDE]] (§6) for reading the State notes
- [x] `T-007` 2026-11-02: Move the link checker into the vault → `System/tools/checklinks.js`, documented in [[Agent-Core-Directives#7. Verification]]
- [x] `T-006` 2026-11-02: Create `/State` notes with SOPs → [[Active-Working-Memory]], [[Task-Backlog]], [[Error-Resolution-Log]]
- [x] `T-005` 2026-11-02: Create `/System` operating rules → [[Agent-Core-Directives]], [[Context-Management-Rules]], [[Token-Optimization]]
- [x] `T-004` 2026-11-02: Create [[CLAUDE]] with Luau/Roblox/wikilink rules
- [x] `T-003` 2026-11-02: Write game design document → [[GDD/Core-Loop]]
- [x] `T-002` 2026-11-02: Research note → [[SQL vs NoSQL - Architectural Differences]]
- [x] `T-001` 2026-11-02: Create [[Project Template]] and point the Obsidian Templates plugin at `/Templates`

## Archived 2026-11-03 (T-044 rollover)
- [x] `T-041` 2026-11-02: `src/shared/Remotes.luau` registry; CrewController + ProgressionService use it and [[Error-Handling-Protocols|Logger]] (no bare warn left)

## Archived 2026-11-03 (T-045 rollover)
- [x] `T-042` 2026-11-02: `tests/shared/*.spec.luau` (EconomyManager, Maid, ErrorCodes, Logger, Remotes) + `tests/mocks/FakePlayer.luau`; `tests` → `ServerStorage.Tests` in `default.project.json`; not run (Jest-Lua not approved, no Studio)
