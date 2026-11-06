---
title: Master Index
created: 2026-11-02
tags:
  - system
  - index
type: system
status: active
---

# Master Index

## TL;DR
- Path → purpose table for every tracked file and folder; read it first to find exact paths.
- Update it in the same task whenever a file is added, moved or deleted.

Read this first to find exact paths ([[Workflow-Rules#13. Index-First Lookup]]). Update it in the same task whenever a file is added, moved or deleted. `/Archive` and other tools' folders are not listed.

| Path | Purpose |
|---|---|
| `CLAUDE.md` | Project rules master |
| `.claudeignore` | Agent ignore list |
| `.claude/settings.json` | Agent permission rules |
| `.obsidian/snippets/vault-colors.css` | Explorer folder colours |
| `.graphifyignore` | Graphify index exclusions |
| `graphify-out/` | Graphify knowledge graph output |
| `Vault-Dashboard.base` | Frontmatter notes dashboard |
| `References/SQL vs NoSQL - Architectural Differences.md` | Database comparison research |
| **System** | |
| `System/Master-Index.md` | Vault path index |
| `System/Agent-Core-Directives.md` | Agent rules entrypoint |
| `System/Context-Management-Rules.md` | Context loading rules |
| `System/Token-Optimization.md` | Token efficiency rules |
| `System/Luau-Architecture.md` | Services/Controllers code structure |
| `System/Security-Standards.md` | Remote networking security |
| `System/Memory-Management.md` | Maid cleanup rules |
| `System/DataStore-Protocol.md` | Persistence session locking |
| `System/Tech-Stack.md` | Languages, platforms, schemas |
| `Workflows/Studio-MCP-Runbook.md` | Studio MCP config, tools, restart steps |
| `System/Error-Handling-Protocols.md` | Errors, codes, logging |
| `System/Performance-Budgets.md` | Performance target limits |
| `System/Security-Policy.md` | Secrets, input, OWASP |
| `System/Firewall-Security.md` | Rate limits, network filtering |
| `System/tools/checklinks.js` | Wikilink checker script |
| `System/tools/link-graphify.js` | Graphify post-export prune/backlinks |
| `System/tools/vault.js` | One-call ranked note search |
| `System/tools/lint.js` | Frontmatter schema + broken-wikilink lint (§8) |
| `System/Remote-Registry.md` | Every RemoteEvent/Function: payload, owner, server validation |
| `Assets/Asset-Registry.base` | Bases view of `#asset` notes: stage, tris, asset ID |
| `Knowledge/00_MOC/Luau-Architecture-MOC.md` | Hub for this game's code: standards → modules → tests |
| `Knowledge/00_MOC/Blender-Roblox-Pipeline-MOC.md` | Model → export → import pipeline, per-asset budgets |
| `Templates/Luau-Module-Note-Template.md` | Doc note for a new Luau module |
| `Templates/Asset-Note-Template.md` | 3D asset tracking note (feeds Asset-Registry) |
| `System/External-Documentation.md` | Orphaned external docs hub — [[External-Documentation]] |
| `System/Engineering-Rules.md` | ADR, testing, security rules |
| `System/Workflow-Rules.md` | Pre-flight, lookup, output rules |
| `Templates/Spec-Note-Template.md` | TL;DR spec note |
| **State** | |
| `State/Active-Working-Memory.md` | Current task snapshot |
| `State/Task-Backlog.md` | Agent task queue |
| `State/Error-Resolution-Log.md` | Agent failure log |
| `State/Long-Term-Memory.md` | Compacted task history |
| **Decisions** | |
| `Decisions/ADR-Template.md` | Architecture decision template |
| `Decisions/ADR-001-Unit-Test-Framework.md` | Jest-Lua accepted |
| **Integrations** | |
| `Integrations/API-Standards.md` | External API rules |
| **Testing** | |
| `Testing/TDD-Standards.md` | Unit testing rules |
| **Deployment** | |
| `Deployment/CI-CD-Pipelines.md` | Build, test, release |
| `Deployment/Pipeline-Template.yml` | CI config template |
| `Deployment/Launch-Checklist.md` | Store page, first 60 s, analytics, live-ops metrics, changelog |
| **Workflows** | |
| `Workflows/Memory-Compaction.md` | Working-memory compaction rule |
| `Workflows/Validation-Loop.md` | Luau compile checks |
| `Workflows/Milestone-Retro.md` | Phase close protocol |
| `Diagrams/Mermaid-Guidelines.md` | Diagram-before-code rule |
| `default.project.json` | Rojo project tree |
| `wally.toml` | Jest-Lua dev dependencies |
| `rokit.toml` | Pinned CLI toolchain |
| `selene.toml` | Lint config |
| **Projects** | |
| `Projects/Dropper/README.md` | Dropper game hub: hierarchy, setup, balancing |
| `Projects/Dropper/default.project.json` | Dropper Rojo tree |
| `Projects/Dropper/src/shared/DropperConfig.luau` | Upgrade catalog, balance math |
| `Projects/Dropper/src/shared/DropperRemotes.luau` | Dropper remote registry |
| `Projects/Dropper/src/server/Services/DataService.luau` | Session-locked DataStore owner |
| `Projects/Dropper/src/server/Services/PlotService.luau` | Plot claim / release |
| `Projects/Dropper/src/server/Services/DropperService.luau` | Ball loop, currency, purchases |
| `Projects/Dropper/src/client/Controllers/BallController.luau` | Pooled ball visuals, popups |
| `Projects/Dropper/src/client/Controllers/ShopController.luau` | Shop UI, currency counter |
| `Projects/Dropper/tools/BuildPlots.luau` | Command-bar plot builder |
| `Projects/Dropper/tests/DropperConfig.spec.luau` | DropperConfig unit spec |
| `Projects/Clone-Army/README.md` | +1 Clone Every Second GDD + build log |
| `Projects/Clone-Army/default.project.json` | Clone Army prod Rojo tree (no tests) |
| `Projects/Clone-Army/test.project.json` | Clone Army test tree (+ specs, DevPackages) |
| `Projects/Clone-Army/Launch-Checklist.md` | Launch blockers, gaps, ops |
| `Projects/Clone-Army/src/shared/CloneConfig.luau` | Spawn/tap/offline/merge rules |
| `Projects/Clone-Army/src/shared/CloneRemotes.luau` | Clone Army remote registry |
| `Projects/Clone-Army/src/server/Services/DataService.luau` | Session-locked DataStore owner |
| `Projects/Clone-Army/src/server/Services/CloneService.luau` | Clone tick, taps, offline gain |
| `Projects/Clone-Army/src/client/Controllers/CloneHudController.luau` | Counter, CLONE! button, merge pop |
| `Projects/Clone-Army/src/client/Controllers/CloneArmyController.luau` | ArmyView per player, culling |
| `Projects/Clone-Army/tests/CloneConfig.spec.luau` | CloneConfig unit spec |
| `Projects/Clone-Army/src/shared/LaneConfig.luau` | Wall HP, rewards, lane geometry |
| `Projects/Clone-Army/src/server/Services/LaneService.luau` | Lane build, server wall breaks |
| `Projects/Clone-Army/src/client/Controllers/LaneController.luau` | Local wall hiding, shatter FX |
| `Projects/Clone-Army/tests/LaneConfig.spec.luau` | LaneConfig unit spec |
| `Projects/Clone-Army/src/shared/PetConfig.luau` | Rarities, odds, egg cost, pet bonus |
| `Projects/Clone-Army/src/server/Services/PetService.luau` | Egg stands, hatch, equip, bonus |
| `Projects/Clone-Army/src/client/Controllers/PetController.luau` | Pets panel, hatch reveal |
| `Projects/Clone-Army/src/client/Controllers/PetFollowerController.luau` | PetView per player, culling |
| `Projects/Clone-Army/src/client/Views/ArmyView.luau` | One player's army render (attributes) |
| `Projects/Clone-Army/src/shared/RetentionConfig.luau` | Daily streak and code rules |
| `Projects/Clone-Army/src/server/CodeList.luau` | Redeemable codes (server-only) |
| `Projects/Clone-Army/src/server/Services/RewardService.luau` | Daily claim, code redeem |
| `Projects/Clone-Army/src/server/Services/LeaderboardService.luau` | Top Rebirths board (OrderedDataStore) |
| `Projects/Clone-Army/src/client/Controllers/RewardController.luau` | Rewards panel UI |
| `Projects/Clone-Army/tests/RetentionConfig.spec.luau` | RetentionConfig unit spec |
| `Projects/Clone-Army/src/shared/SoundConfig.luau` | Sound IDs, volumes, sources |
| `Projects/Clone-Army/src/client/Lib/Sfx.luau` | Client sound player (pooled, rate-capped) |
| `Projects/Clone-Army/src/shared/TutorialConfig.luau` | Tutorial steps, currentStep rule |
| `Projects/Clone-Army/src/client/Controllers/TutorialController.luau` | Tutorial banner, pulse, beam |
| `Projects/Clone-Army/tests/TutorialConfig.spec.luau` | TutorialConfig unit spec |
| `Projects/Clone-Army/src/client/Views/PetView.luau` | One player's pets render (attributes) |
| `Projects/Clone-Army/tests/PetConfig.spec.luau` | PetConfig unit spec |
| `Projects/Clone-Army/src/server/Services/RebirthService.luau` | Rebirth gate, reset, teleport |
| `Projects/Clone-Army/src/client/Controllers/RebirthController.luau` | Rebirth button, confirm dialog |
| `Projects/Clone-Army/src/shared/RaidConfig.luau` | Raid odds, brackets, loot, shields |
| `Projects/Clone-Army/src/server/Services/RaidService.luau` | Raid board, resolve, notices |
| `Projects/Clone-Army/src/client/Controllers/RaidFxController.luau` | Raid charge cinematic |
| `Projects/Clone-Army/src/client/Controllers/RaidController.luau` | Raid board UI, banners |
| `Projects/Clone-Army/tests/RaidConfig.spec.luau` | RaidConfig unit spec |
| `Projects/Clone-Army/src/shared/ShopConfig.luau` | Gamepass/product catalog, IDs |
| `Projects/Clone-Army/src/server/Entitlements.luau` | Per-session pass ownership |
| `Projects/Clone-Army/src/server/Services/ShopService.luau` | ProcessReceipt, passes, DevGrant |
| `Projects/Clone-Army/src/client/Controllers/ShopController.luau` | Shop panel UI |
| `Projects/Clone-Army/tests/ShopConfig.spec.luau` | ShopConfig unit spec |
| `Projects/Clone-Army/tools/balance-sim.js` | Progression sim (pacing per zone) |
| `Projects/Clone-Army/tools/layout-check.js` | HUD fit/overlap check per device |
| `Projects/Clone-Army/src/server/Services/TelemetryService.luau` | AnalyticsService funnel/economy/custom |
| `Projects/Clone-Army/src/shared/UiConfig.luau` | Responsive UI scale rule |
| `Projects/Clone-Army/src/client/Lib/Responsive.luau` | Attaches UIScale to ScreenGuis |
| `Projects/Clone-Army/tests/UiConfig.spec.luau` | UiConfig unit spec |
| `luau-strict.yml` | Selene std; bans wait/spawn/delay |
| **src** | |
| `src/shared/EconomyManager.luau` | Currency transaction rules |
| `src/server/Runtime.server.luau` | Server Service bootstrap |
| `src/server/Services/ProgressionService.luau` | Island tier progression |
| `src/client/Runtime.client.luau` | Client Controller bootstrap |
| `src/client/Controllers/CrewController.luau` | Crew invite UI |
| **Assets** | |
| `Assets/Naming-Conventions.md` | Asset naming rules |
| `Assets/Instance-Hierarchy.md` | Model grouping/rigging |
| **References** | |
| `References/Media/Video-Breakdown-Template.md` | Video mechanic breakdown |
| `References/UI/UI-Hierarchy-Template.md` | UI screen layout |
| `References/Libraries/` | Third-party library docs (empty) |
| `References/ShahClan/` | LihFolk Roblox guides (1,333 notes); start at `00 Start Here.md` |
| `References/SmashBrain/` | SmashBrain vault import (full: 45k notes + all media; text in git, binaries gitignored, only junk left in `D:\24243\SmashBrain.rar`); start at `00 START HERE.md`; import diff in `Import-Manifest.md` |
| `Knowledge/` | PARA hub layer over LihFolk: 10 domain folders, hub at `00_MOC/Roblox-Dev-Hub.md`, 9 gap notes |
| `References/Discord/VFX/Claude-VFX-Prompt-Workflow.md` | Claude VFX prompting |
| `References/Discord/VFX/Free-VFX-Packs.md` | Free crate/ability/weather packs |
| `References/Discord/VFX/VFX-Tools-and-Plugins.md` | VFX plugins, tips |
| `References/Discord/VFX/attachments/` | Downloaded post files |
| `References/Discord/3D-Models/Free-3D-Asset-Packs.md` | Free pets/brainrot/egg packs |
| `References/Discord/3D-Models/One-Stud-Kit.md` | Stud-style scene generator |
| `References/Discord/3D-Models/AI-3D-Tools-and-Tips.md` | AI modeling tools, tips |
| `References/Discord/3D-Models/attachments/` | Downloaded post files |
| `References/Discord/UI-Design/UI-Packs-and-Resources.md` | GUI packs, icons, skills |
| `References/Discord/UI-Design/AI-UI-Workflow-Tips.md` | Less-slop UI, thumbnails |
| `References/Discord/UI-Design/attachments/` | Downloaded post files |
| `References/Discord/Animations/Claude-Animation-Workflow.md` | Blender-MCP animation tips |
| `References/Discord/Animations/attachments/` | R6 IK rig |
| **Lore** | |
| `Lore/World-Bible.md` | Setting core reference |
| `Lore/Faction-Politics.md` | Faction relationships, contracts |
| `Lore/NPC-Profiles.md` | NPC dialogue templates |
| **QA** | |
| `QA/Bug-Tracker.md` | Luau bug log |
| `QA/Playtest-Checklist.md` | Pre-playtest verification steps |
| `QA/Playtest-Log.md` | Player feedback per playtest session |
| **Macros / Templates** | |
| `Macros/Prompt-Library.md` | Reusable agent prompts |
| `Templates/Project Template.md` | Obsidian project template |
| `Templates/Luau-Service-Boilerplate.luau` | Server Service template |
| `Templates/Luau-Controller-Boilerplate.luau` | Client Controller template |
| `src/shared/Maid.luau` | Cleanup task container |
| `src/shared/ErrorCodes.luau` | Error codes, Result type |
| `src/shared/Logger.luau` | Structured JSON logging |
| `src/shared/Remotes.luau` | Remote name registry |
| **tests** | |
| `tests/shared/EconomyManager.spec.luau` | EconomyManager unit tests |
| `tests/shared/Maid.spec.luau` | Maid unit tests |
| `tests/shared/ErrorCodes.spec.luau` | ErrorCodes unit tests |
| `tests/shared/Logger.spec.luau` | Logger unit tests |
| `tests/shared/Remotes.spec.luau` | Remotes unit tests |
| `tests/mocks/FakePlayer.luau` | Player test double |
| `tests/mocks/FakeDataStore.luau` | DataStore test double |
| `tests/server/Services/ProgressionService.spec.luau` | ProgressionService unit tests |
| `tests/client/Controllers/CrewController.spec.luau` | CrewController logic tests |
| `tests/JestRunner.luau` | Runs Jest suite |
| `tests/jest.config.luau` | Jest project config |
| `.gitignore` | Git exclusion rules |
| `.gitattributes` | LF line endings |
| `Workflows/Git-Automation.md` | Auto-commit after validation |
| **GDD** | |
| `GDD/Core-Loop.md` | GDD hub note |
| `GDD/Ideas-Inbox.md` | Unsorted ideas, pass/product ideas, games studied |
| `GDD/Core-Loop/Game-Overview.md` | Premise, genre, audience |
| `GDD/Core-Loop/Design-Pillars.md` | Core design pillars |
| `GDD/Core-Loop/Core-Gameplay-Loops.md` | Nested loops overview |
| `GDD/Core-Loop/Moment-to-Moment-Loop.md` | Second-to-second gameplay |
| `GDD/Core-Loop/Expedition-Session-Loop.md` | Expedition run loop |
| `GDD/Core-Loop/Meta-Loop.md` | Long-term goals loop |
| `GDD/Core-Loop/Loop-Health-Checklist.md` | Loop design checks |
| `GDD/Core-Loop/Multi-Tier-Progression.md` | Progression layers hub |
| `GDD/Core-Loop/Run-Progression-Relic-Cores.md` | In-run relic upgrades |
| `GDD/Core-Loop/Player-Level.md` | Player XP leveling |
| `GDD/Core-Loop/Gear-Tiers.md` | Equipment power tiers |
| `GDD/Core-Loop/Island-Tiers.md` | Base upgrade tiers |
| `GDD/Core-Loop/Reputation-and-Zones.md` | Faction rep, biomes |
| `GDD/Core-Loop/Mastery-and-Prestige.md` | Long-term mastery prestige |
| `GDD/Core-Loop/Season-Track.md` | Seasonal reward track |
| `GDD/Core-Loop/Progression-Pacing-Targets.md` | Unlock timing targets |
| `GDD/Core-Loop/Economy.md` | Economy section hub |
| `GDD/Core-Loop/Currencies-and-Resources.md` | Currency definitions table |
| `GDD/Core-Loop/Faucets-and-Sinks.md` | Currency flow balance |
| `GDD/Core-Loop/Reward-Formulas.md` | Loot reward math |
| `GDD/Core-Loop/Durability-and-Loss.md` | Gear wear, loss |
| `GDD/Core-Loop/Player-Market.md` | Player trading rules |
| `GDD/Core-Loop/NPC-Vendors.md` | NPC price limits |
| `GDD/Core-Loop/Monetization-Guardrails.md` | Ethical monetization rules |
| `GDD/Core-Loop/Economy-Telemetry-and-Levers.md` | Economy tuning levers |
| `GDD/Core-Loop/Multiplayer-Mechanics.md` | Multiplayer section hub |
| `GDD/Core-Loop/Crew-Formation-and-Matchmaking.md` | Crew matchmaking rules |
| `GDD/Core-Loop/Crew-Roles.md` | Soft crew roles |
| `GDD/Core-Loop/Crew-Size-Difficulty-Scaling.md` | Difficulty by crew |
| `GDD/Core-Loop/Cooperative-Mechanics.md` | Co-op interaction mechanics |
| `GDD/Core-Loop/Competitive-Layer.md` | Competitive modes, leaderboards |
| `GDD/Core-Loop/Social-and-Persistent-Multiplayer.md` | Hubs, social persistence |
| `GDD/Core-Loop/Anti-Griefing-and-Fair-Play.md` | Griefing prevention rules |
| `GDD/Core-Loop/Network-and-Technical-Requirements.md` | Netcode technical requirements |
| `GDD/Core-Loop/Session-Structure.md` | Play session pacing |
| `GDD/Core-Loop/Retention-and-Live-Ops.md` | Retention, live ops |
| `GDD/Core-Loop/Key-Metrics-and-Telemetry.md` | Game KPIs telemetry |
| `GDD/Core-Loop/Risks-and-Open-Questions.md` | Design risks, questions |
| `GDD/Core-Loop/Tuning-Reference.md` | Numbers tuning reference |
