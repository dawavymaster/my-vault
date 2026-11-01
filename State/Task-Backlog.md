---
title: Task Backlog
created: 2026-11-02
tags:
  - state
  - agent
  - tasks
type: state
status: active
---

# Task Backlog

A queue of agent work: requested, in progress, blocked, and done.
- Governed by [[Agent-Core-Directives]].
- The item being worked on is mirrored in [[Active-Working-Memory]]; failures link to [[Error-Resolution-Log]].

---

## In Progress
<!-- At most 1 item. It must match "Active task" in Active-Working-Memory -->
- —

## Queued
<!-- Highest priority first -->
- [ ] `T-021` 2026-11-02: Bring ProgressionService persistence up to [[DataStore-Protocol]] (session lock, backoff) (Maid.luau done in T-035) · priority: high · suggested

## Blocked
- —

## Done
<!-- Newest first. Keep only the last 20 here; move older items to the Archive -->
- [x] `T-039` 2026-11-02: Rokit 1.2.0 (user ran self-install) + rojo 7.7.1, luau-lsp 1.70.1, selene 0.32.0, wally 0.3.2 in `rokit.toml`; Jest 3.10.0 via `wally install`; `selene.toml`; first [[Validation-Loop]] run: 41 strict type errors fixed, sourcemap/types/lint all pass; Jest suite not run yet (Studio closed)
- [x] `T-017` 2026-11-02: `src/server/Services/ProgressionService.luau`, `src/client/Controllers/CrewController.luau` + `Runtime.server.luau` / `Runtime.client.luau`; old Scripts removed; DI deps for tests; specs + `tests/mocks/FakeDataStore.luau`; gamepad toggle added; not run (no tooling/Studio)
- [x] `T-043` 2026-11-02: [[Decisions/ADR-001-Unit-Test-Framework]] accepted; `wally.toml`, `tests/JestRunner.luau`, `tests/jest.config.luau`; DevPackages → `ServerStorage.DevPackages`; [[Tech-Stack]] + [[TDD-Standards]] updated
- [x] `T-042` 2026-11-02: `tests/shared/*.spec.luau` (EconomyManager, Maid, ErrorCodes, Logger, Remotes) + `tests/mocks/FakePlayer.luau`; `tests` → `ServerStorage.Tests` in `default.project.json`; not run (Jest-Lua not approved, no Studio)
- [x] `T-041` 2026-11-02: `src/shared/Remotes.luau` registry; CrewController + ProgressionService use it and [[Error-Handling-Protocols|Logger]] (no bare warn left)
- [x] `T-040` 2026-11-02: `src/shared/ErrorCodes.luau` + `src/shared/Logger.luau`; codes GEN_000/001, PROG_401/402, AUTH_601 added to [[Error-Handling-Protocols#2. Custom Error Codes]]
- [x] `T-038` 2026-11-02: git repo (`main`), `.gitignore`, `.gitattributes` (LF); 4 commits, all `(unverified)`
- [x] `T-037` 2026-11-02: Stack + schemas → [[Tech-Stack]]; rule [[CLAUDE#16. Tech Stack Compatibility]]; fixed §14/§15 text split from T-031 edit
- [x] `T-036` 2026-11-02: Commit-after-validation rule → [[Git-Automation]]; vault is not a git repo yet
- [x] `T-035` 2026-11-02: OOP boilerplates `Templates/Luau-Service-Boilerplate.luau`, `Templates/Luau-Controller-Boilerplate.luau` + `src/shared/Maid.luau`; Runtime passes `self`; rule in [[CLAUDE#10. Engineering Pre-Flight Check]]; validation skipped (no tooling)
- [x] `T-033` 2026-11-02: Diagram-first rule → [[Mermaid-Guidelines]], added to [[CLAUDE#10. Engineering Pre-Flight Check]]
- [x] `T-032` 2026-11-02: Compile-check workflow → [[Validation-Loop]] + `default.project.json`; tooling not installed, so no check has run yet
- [x] `T-031` 2026-11-02: Luau patch-only output rule → [[CLAUDE#14. Strict Code Output]]
- [x] `T-030` 2026-11-02: `Untitled.base` (empty) → `Vault-Dashboard.base`, with 6 views over `type`/`status`/`tags`
- [x] `T-029` 2026-11-02: Compaction rule → [[Memory-Compaction]]; history file [[Long-Term-Memory]]
- [x] `T-028` 2026-11-02: Path index → [[Master-Index]] (68 files); index-first rule [[CLAUDE#13. Index-First Lookup]]
- [x] `T-027` 2026-11-02: `/Macros` → [[Prompt-Library]] (UI controller, DataStore service, backlog execution)
- [x] `T-026` 2026-11-02: `/QA` → [[Bug-Tracker]], [[Playtest-Checklist]]; rule [[CLAUDE#12. QA Logging]]
- [x] `T-025` 2026-11-02: `/Lore` → [[World-Bible]], [[Faction-Politics]], [[NPC-Profiles]] (`type: lore`, faction names are placeholders)
- [x] `T-024` 2026-11-02: `/Assets` → [[Naming-Conventions]], [[Instance-Hierarchy]], linked from [[Agent-Core-Directives]]
- [x] `T-023` 2026-11-02: `/References` (`Media/`, `Libraries/`, `UI/`) + [[Video-Breakdown-Template]], [[UI-Hierarchy-Template]]; lookup rule [[CLAUDE#11. References Lookup]]
- [x] `T-022` 2026-11-02: Pre-flight rule → [[CLAUDE#10. Engineering Pre-Flight Check]]
- [x] `T-020` 2026-11-02: Persistence rules → [[DataStore-Protocol]] (session lock, backoff, PlayerRemoving + BindToClose)
- [x] `T-019` 2026-11-02: Cleanup rules + Maid → [[Memory-Management]]
- [x] `T-018` 2026-11-02: Networking manifesto → [[Security-Standards]]
- [x] `T-016` 2026-11-02: Services/Controllers architecture → [[Luau-Architecture]], linked from [[Agent-Core-Directives]]
- [x] `T-015` 2026-11-02: Crew client → `src/client/CrewController.client.luau` (invite input, crew panel on `C`, invite prompt, RemoteEvent placeholders in `ReplicatedStorage.Remotes`); from [[Crew-Roles]], [[Crew-Formation-and-Matchmaking]]
- [x] `T-014` 2026-11-02: Island progression server → `src/server/ProgressionService.server.luau` (DataStore load/save, tier validation, `RequestIslandTierUnlock`); from [[Island-Tiers]], [[Multi-Tier-Progression]]
- [x] `T-013` 2026-11-02: Economy rules module → `src/shared/EconomyManager.luau`; from [[Currencies-and-Resources]], [[Player-Market]], [[NPC-Vendors]]
- [x] `T-012` 2026-11-02: Create `/Archive`, block it via `.claudeignore` + `.claude/settings.json` deny rule; nothing was marked deprecated/finished, so nothing was moved
- [x] `T-011` 2026-11-02: Add `type`/`status`/`tags` frontmatter to every note; tag-first Grep rule in [[CLAUDE#8. Frontmatter & Tag-First Discovery]]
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

## Archive
- —

---

## Standard Operating Procedure

### SOP-1. Item format
```
- [ ] `T-###` YYYY-MM-DD: <imperative summary> · priority: high|med|low · files: [[Note]], path · notes
```
| Rule | Detail |
|---|---|
| ID | Sequential `T-###`; never reuse a number. The next ID is the highest existing number + 1 (find it with Grep `T-\d+`) |
| Status | Given by the section the item sits in, not by a field |
| Links | Wikilinks for notes; plain paths for code under `src/` ([[CLAUDE]]) |
| Blocked items | Add `· blocked-by: <question or E-###>` |

### SOP-2. When to update
| Trigger | Action |
|---|---|
| The user gives a new request | Add it to **Queued**, or straight to **In Progress** if work starts now |
| Work starts | Move the item to **In Progress**; update [[Active-Working-Memory#Current State]] |
| A multi-step task is found to need extra steps | Add the steps as indented child items (`  - [ ] …`) under the parent |
| A command finishes a step | Tick the child item. **Don't** log every command; that belongs in [[Active-Working-Memory]] |
| A command fails and the item can't continue | Move it to **Blocked** with `blocked-by: E-###` from [[Error-Resolution-Log]] |
| An error is resolved | Move the item back to **Queued** or **In Progress** |
| The task finishes and has been checked ([[Agent-Core-Directives#7. Verification]]) | Tick it, add the date and a one-line outcome with links to what was produced, move it to the top of **Done** |
| The user cancels | Delete the item from **Queued**; if it was in progress, log `cancelled` in **Done** |

### SOP-3. Rules
1. **One item in progress at a time.** It must match [[Active-Working-Memory]].
2. Make each change as a small edit inside its section ([[Token-Optimization#5. Edit Economy]]).
3. Only the user sets priority. The agent may suggest one but never reorders the user's items without saying so.
4. Don't add items the user didn't ask for. Suggested follow-ups go in **Queued** tagged `· suggested`, and the user is told in one line.
5. Every **Done** item must link to its outputs, so the backlog doubles as an index of past work.

### SOP-4. Session start
1. Read **In Progress** and **Blocked** only ([[Context-Management-Rules#1. Context Budget]]).
2. For each blocked item, check whether the reason still applies (e.g. the linked [[Error-Resolution-Log]] entry is now resolved).

### SOP-5. Housekeeping
- When **Done** has more than 20 items, move the oldest to **Archive**, keeping their IDs and links.
- If links in items break after a rename, fix them per [[Agent-Core-Directives#5. Link Integrity]].

---

## Related
- [[Agent-Core-Directives]]: [[Agent-Core-Directives#1. Priority Order|priority order]], [[Agent-Core-Directives#7. Verification|verification]]
- [[Active-Working-Memory]] · [[Error-Resolution-Log]]
- [[Context-Management-Rules]] · [[Token-Optimization]]
