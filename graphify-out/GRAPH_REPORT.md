# Graph Report - My Vault  (2026-11-03)

## Corpus Check
- 108 files · ~60,722 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 912 nodes · 1733 edges · 64 communities (61 shown, 3 thin omitted)
- Extraction: 92% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 129 edges (avg confidence: 0.84)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- SQL vs NoSQL Reference
- Vault Tooling Scripts
- Knowledge MOC Hub
- CI Pipeline Template
- Runtime & Master Index
- Multiplayer Design
- Economy & Progression Code
- Multi-Tier Progression
- Luau Boilerplates & Maid
- Engineering Rules & APIs
- Crew Roles
- Error Codes & Handling
- Asset Naming & Hierarchy
- Memory Management
- GDD Hub & Metrics
- Islands, Rep & Contracts
- Selene Config
- QA & Bug Tracking
- Logger Module
- Validation & Git Loop
- Expedition Session Loop
- World Bible & Squall
- Security Policy & Firewall
- Obsidian Markdown Skill
- TDD & Jest-Lua
- Rewards & Co-op
- DataStore Session Locking
- Anti-Griefing & Telemetry
- Nested Gameplay Loops
- Workflow Rules
- Tech Stack Versions
- Economy Faucets & Sinks
- JSON Canvas Skill
- Agent Core Directives
- Luau Architecture
- Animation & Blender Tools
- AI Asset Workflows
- Free Asset Packs
- Retro & Compaction
- Bases Reference
- Currencies
- Market Pricing & Risks
- Token Optimization
- CI/CD Pipelines
- Copilot Skills
- Faction Politics
- Market & Persistence Tuning
- Active Working Memory
- Bases Date Functions
- Remote Security Standards
- AI 3D Generators
- UI Packs
- CLAUDE.md Rules
- fetch-x (sh)
- youtube-transcript (sh)
- Backlog & Prompt Library
- Video Breakdown Template
- Context Management
- fetch-x (ps1)
- youtube-transcript (ps1)
- Bases Skill
- Callouts Reference
- One-Stud Kit
- Selene Lint Hook

## God Nodes (most connected - your core abstractions)
1. `SQL vs NoSQL - Architectural Differences` - 56 edges
2. `GDD: Core Loop (Driftwrights)` - 53 edges
3. `Master Index` - 50 edges
4. `Agent Core Directives` - 42 edges
5. `Tech Stack` - 41 edges
6. `Task Backlog` - 40 edges
7. `Luau Architecture` - 40 edges
8. `Validation Loop` - 35 edges
9. `Security Standards` - 34 edges
10. `Workflow Rules` - 33 edges

## Surprising Connections (you probably didn't know these)
- `Jest-Lua` --semantically_similar_to--> `TestEZ (rejected)`  [INFERRED] [semantically similar]
  Testing/TDD-Standards.md → Decisions/ADR-001-Unit-Test-Framework.md
- `Architectural Lessons Summary` --semantically_similar_to--> `QA Logging (§12)`  [INFERRED] [semantically similar]
  Workflows/Milestone-Retro.md → System/Workflow-Rules.md
- `TemplateController.new()` --calls--> `Maid.new()`  [INFERRED]
  Templates/Luau-Controller-Boilerplate.luau → src/shared/Maid.luau
- `TemplateService.new()` --calls--> `Maid.new()`  [INFERRED]
  Templates/Luau-Service-Boilerplate.luau → src/shared/Maid.luau
- `Roblox Secrets Store (HttpService:GetSecret)` --references--> `Error Resolution Log`  [EXTRACTED]
  Integrations/API-Standards.md → State/Error-Resolution-Log.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Obsidian Markdown skill and its focused reference files** — copilot_skills_obsidian_markdown_skill, copilot_skills_obsidian_markdown_references_callouts, copilot_skills_obsidian_markdown_references_embeds, copilot_skills_obsidian_markdown_references_properties [EXTRACTED 1.00]
- **Block ID addressing for links and list embeds** — copilot_skills_obsidian_markdown_skill_block_references, copilot_skills_obsidian_markdown_skill_wikilinks, copilot_skills_obsidian_markdown_references_embeds_list_embed [INFERRED 0.85]
- **Scrap faucet/sink balance and monitoring** — gdd_core_loop_faucets_and_sinks_faucets, gdd_core_loop_faucets_and_sinks_sinks, gdd_core_loop_faucets_and_sinks_health_rule, gdd_core_loop_economy_telemetry_and_levers_sink_faucet_ratio_alert, gdd_core_loop_durability_and_loss_repair_cost_formula, gdd_core_loop_currencies_and_resources_scrap [INFERRED 0.85]
- **Expedition depths Shallows to Eye Wall under Squall pressure** — gdd_core_loop_expedition_session_loop_shallows, gdd_core_loop_expedition_session_loop_midstorm, gdd_core_loop_expedition_session_loop_eye_wall, gdd_core_loop_expedition_session_loop_squall_timer, gdd_core_loop_expedition_session_loop_beacon_anchors, gdd_core_loop_expedition_session_loop_extract [EXTRACTED 1.00]
- **CI/CD build-test-release-rollback pipeline** — deployment_ci_cd_pipelines_build_stage, deployment_ci_cd_pipelines_test_stage, deployment_ci_cd_pipelines_release_stage, deployment_ci_cd_pipelines_rollback, testing_tdd_standards_jest_lua [EXTRACTED 1.00]
- **Market price stability controls** — gdd_core_loop_npc_vendors_sell_back_floor, gdd_core_loop_npc_vendors_buy_ceiling, gdd_core_loop_player_market_price_bands, gdd_core_loop_player_market_sale_tax, gdd_core_loop_key_metrics_and_telemetry_sink_faucet_ratio [INFERRED 0.85]
- **No pay-for-power / options-not-stats rules** — gdd_core_loop_monetization_guardrails_cosmetic_only_monetization, gdd_core_loop_season_track_no_power_rule, gdd_core_loop_player_level_options_not_stats, gdd_core_loop_player_market_gear_bound_on_craft [INFERRED 0.85]
- **Six-tier progression stack** — gdd_core_loop_run_progression_relic_cores, gdd_core_loop_player_level, gdd_core_loop_island_tiers, gdd_core_loop_reputation_and_zones, gdd_core_loop_mastery_and_prestige, gdd_core_loop_season_track [EXTRACTED 1.00]
- **Packet compression pipeline (bitmask -> quantize -> buffer -> remote)** — knowledge_03_networking_security___buffers_packet_compression_delta_encoding, knowledge_03_networking_security___buffers_packet_compression_quantization, knowledge_03_networking_security___buffers_packet_compression_remote_batching [EXTRACTED 1.00]
- **Roblox Dev Hub domain MOC tree** — knowledge_00_moc_roblox_dev_hub, knowledge_00_moc_moc_luau_core, knowledge_00_moc_moc_engine_datamodel, knowledge_00_moc_moc_networking_security, knowledge_00_moc_moc_ui_ux, knowledge_00_moc_moc_toolchain_devops, knowledge_00_moc_moc_game_systems, knowledge_00_moc_moc_performance, knowledge_00_moc_moc_monetization_compliance, knowledge_00_moc_moc_community_resources [EXTRACTED 1.00]
- **Driftwright contract factions** — lore_faction_politics_driftwrights, lore_faction_politics_keel_union, lore_faction_politics_prism_circle, lore_faction_politics_choir_keepers, lore_faction_politics_undertow_compact [EXTRACTED 1.00]
- **World Bible lore concepts mapped to gameplay systems** — lore_world_bible_the_squall, lore_world_bible_relic_cores, lore_world_bible_aether, lore_world_bible_scrap, lore_world_bible_biome_depths, gdd_core_loop_expedition_session_loop, gdd_core_loop_currencies_and_resources [EXTRACTED 1.00]
- **Reference-driven Claude asset workflows (animation, UI, VFX, 3D)** — references_discord_animations_claude_animation_workflow_references_and_detail, references_discord_ui_design_ai_ui_workflow_tips_references_beat_prompts, references_discord_vfx_claude_vfx_prompt_workflow_interview_spec_build, references_discord_vfx_vfx_tools_and_plugins_youtube_vfx_guides, references_discord_3d_models_ai_3d_tools_and_tips_score_before_returning [INFERRED 0.75]
- **QA loop: playtest checks log bugs linked to System standards** — qa_playtest_checklist, qa_bug_tracker, system_security_standards, system_memory_management, system_datastore_protocol [EXTRACTED 1.00]
- **Session-locked persistence flow** — system_datastore_protocol_load, system_datastore_protocol_save, system_datastore_protocol_withretry, system_datastore_protocol_session_locking, system_datastore_protocol_bindtoclose_shutdown [EXTRACTED 1.00]
- **Server-authority security stack** — system_security_standards, system_security_policy, system_firewall_security, system_error_handling_protocols [INFERRED 0.85]
- **Agent rule priority chain** — claude, system_agent_core_directives, system_context_management_rules, system_token_optimization [EXTRACTED 1.00]
- **Luau change pipeline: patch -> validate -> commit -> update State** — system_workflow_rules_strict_code_output, workflows_validation_loop, workflows_git_automation_commit_rule, state_active_working_memory [EXTRACTED 1.00]
- **Validation Loop checks** — workflows_validation_loop_rojo_sourcemap, workflows_validation_loop_luau_lsp_analyze, workflows_validation_loop_luau_analyze, workflows_validation_loop_selene [EXTRACTED 1.00]
- **Milestone close: retro, compaction, backlog reset** — workflows_milestone_retro, workflows_memory_compaction, state_task_backlog, state_long_term_memory [EXTRACTED 1.00]

## Communities (64 total, 3 thin omitted)

### Community 0 - "SQL vs NoSQL Reference"
Cohesion: 0.06
Nodes (45): SQL vs NoSQL - Architectural Differences, Abadi - Consistency Tradeoffs (PACELC, 2012), ACID, B+tree Storage Engine, BASE, Chang et al. - Bigtable (OSDI 2006), CAP Theorem, Apache Cassandra (+37 more)

### Community 1 - "Vault Tooling Scripts"
Cohesion: 0.06
Nodes (32): files, fs, notes, path, alive, cp, dir, fs (+24 more)

### Community 2 - "Knowledge MOC Hub"
Cohesion: 0.12
Nodes (33): MOC: Resource Hub & Community, MOC: Engine & DataModel, MOC: Game Systems & Algorithms, MOC: Luau Core & Compiler, MOC: Monetization, Analytics & Compliance, MOC: Networking, Security & Buffers, MOC: Performance Optimization & Profiling, MOC: Frameworks, Toolchain & DevOps (+25 more)

### Community 3 - "CI Pipeline Template"
Cohesion: 0.08
Nodes (33): runs-on, steps, environment, if, needs, runs-on, steps, environment (+25 more)

### Community 4 - "Runtime & Master Index"
Cohesion: 0.09
Nodes (5): Master Index, FakeDataStore.new(), maybeFail(), FakePlayer.new(), newPlayer()

### Community 5 - "Multiplayer Design"
Cohesion: 0.07
Nodes (22): 6.7 Competitive Layer (post-launch), Regatta Skiff Racing, Salvage Race Mode, 6.3 Difficulty Scaling by Crew Size, Crew Size Scaling Multipliers, 2. Design Pillars, Crew Island, Core Loop — 6. Multiplayer Mechanics (+14 more)

### Community 6 - "Economy & Progression Code"
Cohesion: 0.13
Nodes (17): ProgressionService.sanitize(), ProgressionService.validateIslandTier(), toNonNegativeInt(), EconomyManager.canDirectTrade(), EconomyManager.canSpend(), EconomyManager.canUseMarket(), EconomyManager.grantableEarn(), EconomyManager.isPriceInBand() (+9 more)

### Community 7 - "Multi-Tier Progression"
Cohesion: 0.12
Nodes (17): 4.3 Gear Tiers, Gear Slots, Core Loop — 4.6 T6 — Mastery & Prestige, Prestige (Level 50 to 1), Role Mastery, Tool Mastery (10 ranks), Core Loop — 4. Multi-Tier Progression, Core Loop — 4.2 T2 — Player Level (1–50) (+9 more)

### Community 8 - "Luau Boilerplates & Maid"
Cohesion: 0.15
Nodes (16): Maid.new(), TemplateController._buildUi(), TemplateController.Init(), TemplateController.new(), TemplateController._render(), TemplateController._setState(), TemplateController.Start(), getRemotesFolder() (+8 more)

### Community 9 - "Engineering Rules & APIs"
Cohesion: 0.14
Nodes (12): ADR Template, ADR Status Lifecycle, API Standards, HTTP Limit 500 requests/min per server, New Integration Checklist, Engineering Rules, §18 External Integrations, Performance Budgets (+4 more)

### Community 10 - "Crew Roles"
Cohesion: 0.17
Nodes (13): 6.4 Crew Roles, Cutter Role, Rigger+Navigator Deep-bank Synergy, Medic-Mechanic Role, Navigator Role, Rigger Role, Warden-breaker Role, Extract Phase (+5 more)

### Community 11 - "Error Codes & Handling"
Cohesion: 0.14
Nodes (14): ErrorCodes.fail(), ErrorCodes.get(), ErrorCodes.isRetryable(), ErrorCodes.publicMessage(), §20 Error Handling, Error Handling Protocols, Custom Error Codes (<DOMAIN>_<NNN>), Shared Logger module (+6 more)

### Community 12 - "Asset Naming & Hierarchy"
Cohesion: 0.16
Nodes (8): Instance Hierarchy, Asset Storage Locations (ReplicatedStorage/ServerStorage/Workspace.Runtime), Model Import Checklist, Asset Naming Conventions, Audio Naming (SFX_Source_Action_NN), Instance & Code Naming (Services, Remotes, Attachments), Asset Type Prefixes (MDL, MSH, TEX, MAT, UI, SFX, MUS, AMB, ANM, VFX), Asset Name Validation Regex

### Community 13 - "Memory Management"
Cohesion: 0.15
Nodes (8): Mermaid Guidelines, Complex System Criteria, Crew Panel UI State Machine, Refinery Passive Production Loop, Memory Management, Maid cleanup task container, Maid.Clean, Cleanup on PlayerRemoving

### Community 14 - "GDD Hub & Metrics"
Cohesion: 0.16
Nodes (15): GDD: Core Loop (Driftwrights), Driftwrights (working title), 1. Game Overview, Driftwright Fantasy (scavenger-engineer), Core Loop — 8. Key Metrics & Telemetry, Extraction Success Rate (65-75%), Payer Conversion (3-6%), D1/D7/D30 Retention Targets (40/18/8%) (+7 more)

### Community 15 - "Islands, Rep & Contracts"
Cohesion: 0.17
Nodes (15): Gear Tier Ladder (Scrapforged to Squall-born), Core Loop — 4.4 T4 — Island Tiers (shared crew base), Skyport (fast-travel), Squall Lightning Rod, Contracts Board, Core Loop — 4.5 T5 — Reputation & Zones, Faction Reputation (7 ranks), Hollow Choir Biome (Season 2) (+7 more)

### Community 16 - "Selene Config"
Cohesion: 0.17
Nodes (15): required, type, base, args, deprecated, message, replace, globals (+7 more)

### Community 17 - "QA & Bug Tracking"
Cohesion: 0.15
Nodes (12): Other Macros (bug fix, mimic, link check, playtest prep), Bug Tracker, Bug Entry Template (B-###), Regression Patterns, Bug Severity Levels (Critical/Major/Minor), Playtest Checklist, Data & Persistence Checks, Memory Checks (+4 more)

### Community 18 - "Logger Module"
Cohesion: 0.21
Nodes (13): defaultSink(), isThrottled(), Logger.configure(), Logger.Critical(), Logger.Debug(), Logger._emit(), Logger.Error(), Logger.Info() (+5 more)

### Community 19 - "Validation & Git Loop"
Cohesion: 0.18
Nodes (11): T-039 Rokit toolchain + first Validation-Loop run, Git Automation, Commit Message Format [Action]: [Brief description], Validation Loop, default.project.json, globalTypes.d.luau, luau-analyze (fallback), luau-lsp analyze (+3 more)

### Community 20 - "Expedition Session Loop"
Cohesion: 0.14
Nodes (14): 6.2 Crew Formation & Matchmaking, Open-Slot Backfill (Shallows only), Matchmaking Factors (ping, Gear Score band, depth access), 3.2 Session Loop: the Expedition, Debrief Phase, Depth 3: Eye Wall, Launch Phase, Depth 2: Midstorm (+6 more)

### Community 21 - "World Bible & Squall"
Cohesion: 0.16
Nodes (10): The Squall (living storm), World Bible: Driftwrights, Beacon Anchors, Cloud Sea, Hollow Choir (Biome), The Breaking, The Squall, Timeline (Lofted Age, Breaking, Drift, Now) (+2 more)

### Community 22 - "Security Policy & Firewall"
Cohesion: 0.15
Nodes (10): §23 Network Security Cross-Reference, Firewall Security, Database Access rules, Endpoint Design Checklist, Ingress Filtering, Security Policy, Dependencies & Assets rules, OWASP Top 10 to Roblox mapping (+2 more)

### Community 23 - "Obsidian Markdown Skill"
Cohesion: 0.20
Nodes (11): Properties Reference, Link Property (Quoted Wikilink), Property Types, Reserved Properties (tags, aliases, cssclasses), Obsidian Markdown Skill, Obsidian Comments (%%), Embeds, Inline Nested Tags (+3 more)

### Community 24 - "TDD & Jest-Lua"
Cohesion: 0.21
Nodes (11): ADR-001: Unit Test Framework, Custom Test Runner (rejected), TestEZ (rejected), Rojo/Wally Install Tooling, T-043 ADR-001 Jest unit test framework, TDD Standards, Definition of Done (new feature), Fakes (FakeDataStore, FakeHttpService, FakePlayer) (+3 more)

### Community 25 - "Rewards & Co-op"
Cohesion: 0.15
Nodes (7): 6.5 Cooperative Mechanics, XP Curve round(250 x L^1.45), Core Loop — 5.3 Reward Formulas, Expedition Scrap Reward Formula, Upgrade Cost Curve 400 x tier^1.6 x 1.5^n, Loot Split 70/30, Upgrade Cost Formula

### Community 26 - "DataStore Session Locking"
Cohesion: 0.20
Nodes (7): DataStore Protocol, BindToClose shutdown save, DataService (single DataStore owner), load (session-locked), save (session-locked), withRetry exponential backoff, DataStore/MemoryStore budget

### Community 27 - "Anti-Griefing & Telemetry"
Cohesion: 0.17
Nodes (8): 6.8 Anti-Griefing & Fair Play, AFK Inactivity Auto-return (90 s), Personal Instanced Loot, RMT/Bot Countermeasures (price bands, trade limits, bind-on-craft), Vote-kick (3 of 4, Prep/Shallows only), Materials (Rustplate, Stormglass...), 5.8 Economy Telemetry & Levers, Economy Telemetry Signals & Levers

### Community 28 - "Nested Gameplay Loops"
Cohesion: 0.19
Nodes (10): 3. Core Gameplay Loops, Time to First Fun (<60 s), Core Loop — 3.3 Meta Loop (days–weeks), Crafting & Upgrading Gear, Island Building, Core Loop — 3.1 Moment-to-Moment Loop (5–30 s), Core Verbs (Move, Grapple, Scan, Cut, Fight, Carry, Repair, Signal), Haul Inventory (+2 more)

### Community 29 - "Workflow Rules"
Cohesion: 0.23
Nodes (6): T-044 Token diet (CLAUDE.md slimming), T-045 TL;DR note standard, Workflow Rules, vault.js lookup tool, Spec Note Template, TL;DR Section

### Community 30 - "Tech Stack Versions"
Cohesion: 0.17
Nodes (11): Tech Stack, Jest-Lua 3.10.0, Luau (--!strict), luau-lsp 1.70.1, MemoryStoreService cross-server state, Planned stores (CrewData_v1, Purchases_v1, Market, Matchmaking), Rojo 7.7.1, Rokit 1.2.0 (+3 more)

### Community 31 - "Economy Faucets & Sinks"
Cohesion: 0.20
Nodes (8): Scrap (soft currency), 5.4 Durability & Loss, 5. Economy, Sink/Faucet Ratio < 0.8 Alert, 5.2 Faucets & Sinks, Scrap/Material Faucets, Scrap Sinks (island, upgrades, crafting, repairs, tax), Sink/Faucet Target 0.85-0.95

### Community 32 - "JSON Canvas Skill"
Cohesion: 0.22
Nodes (7): JSON Canvas Examples, Connected Notes Example, Grouped Board Example, JSON Canvas Skill, JSON Canvas 1.0, kepano/obsidian-skills, kepano/obsidian-skills

### Community 33 - "Agent Core Directives"
Cohesion: 0.20
Nodes (6): Query: Why does GDD Core Loop connect Currencies to many communities, Agent Core Directives, checklinks.js link checker, Note Conventions (frontmatter, implemented_by, <100 lines), Vault Map, Task Verification Checklist

### Community 34 - "Luau Architecture"
Cohesion: 0.27
Nodes (8): DialogueController, Luau Architecture, Controllers (client logic modules), ExampleController template, ExampleService template, Remotes created by Services in Init, Runtime bootstrap (one Script per side), Services (server logic modules)

### Community 35 - "Animation & Blender Tools"
Cohesion: 0.24
Nodes (9): Connect Blender, Claude Animation Workflow, Blender MCP, Example Animation Prompts (Mythic), R6 IK Rig (.blend), Sine In/Out Easing, VFX Tools and Plugins, Eclipse Animator (+1 more)

### Community 36 - "AI Asset Workflows"
Cohesion: 0.20
Nodes (5): AI UI Workflow Tips, Perfect +1 Workflow, Thumbnail Prompt (image model), Claude VFX Prompt Workflow, Custom Assets Generated and Uploaded

### Community 37 - "Free Asset Packs"
Cohesion: 0.20
Nodes (9): Free 3D Asset Packs (die), LOS Custom Pack, Pets Asset Pack, Steal An Egg: Animal Models, StudPack 1, Free VFX Packs (die), Ability VFX Pack, Crate System (+1 more)

### Community 38 - "Retro & Compaction"
Cohesion: 0.24
Nodes (8): Long Term Memory, §24 Milestone Retro, Memory Compaction, Compaction Procedure, Milestone Retro, Archive Old Backlog Items, Reset Active Working State, Retro Trigger Check

### Community 39 - "Bases Reference"
Cohesion: 0.20
Nodes (10): Bases Functions Reference, Bases Common Methods, File Methods (hasTag, hasProperty, inFolder), Embeds Reference, Image Embed Sizing, List Embed via Block ID, Audio and Video Embed, PDF Embed (page/height) (+2 more)

### Community 40 - "Currencies"
Cohesion: 0.24
Nodes (9): 5.1 Currencies & Resources, Aether (premium currency), Blueprint Fragments, Crew Tokens (social currency), Cosmetic-first F2P Business Model, Query: What connects the 179 isolated nodes, Aether, Driftwrights (+1 more)

### Community 41 - "Market Pricing & Risks"
Cohesion: 0.22
Nodes (6): Sink/Faucet Ratio (0.85-0.95), Interest Management (~250 studs), Core Loop — 5.6 NPC Vendors (price floor & ceiling), Core Loop — 9. Risks & Open Questions, Economy Inflation Risk, Market Manipulation Risk

### Community 42 - "Token Optimization"
Cohesion: 0.22
Nodes (6): Link Checker, Token Optimization, Token Anti-Patterns, Read Sizing, Grep Search Patterns, Tool Selection table

### Community 43 - "CI/CD Pipelines"
Cohesion: 0.25
Nodes (6): CI/CD Pipelines, Build Stage (Rokit + Rojo build), Deployment Environments (dev/staging/prod), Release Stage (Open Cloud Place Publishing), ROBLOX_API_KEY CI Secret, §25 Deployment

### Community 44 - "Copilot Skills"
Cohesion: 0.28
Nodes (7): copilot-fetch-x Skill, Copilot Plus License, fetch-x.sh / fetch-x.cmd, copilot-youtube-transcript Skill, Copilot Plus License, youtube-transcript.sh / .cmd, External Documentation

### Community 45 - "Faction Politics"
Cohesion: 0.44
Nodes (9): Core Loop — 5.7 Monetization Guardrails, Faction Politics, The Choir Keepers (Hollow Choir), Driftwrights (neutral contractors), Faction cosmetics (earned, never sold), The Keel Union (Rustreach), The Prism Circle (Glasswind), Faction Rank Titles (+1 more)

### Community 46 - "Market & Persistence Tuning"
Cohesion: 0.31
Nodes (9): Core Loop — 6.9 Network & Technical Requirements, Reconnect within 120 s, Transactional Persistence (ACID market), Core Loop — 5.5 Player Market (Trading), Market Stall / Hub Bazaar, Core Loop Tuning Reference, Market Tax 8% / Listing Fee 1%, Reconnect Window 120 s (+1 more)

### Community 47 - "Active Working Memory"
Cohesion: 0.28
Nodes (6): Query: Why does Master Index connect Memory Compaction to many communities, Autonomous Backlog Execution Prompt, Active Working Memory, Current State, Decisions This Task, Open Questions for the User

### Community 48 - "Bases Date Functions"
Cohesion: 0.25
Nodes (5): date(), Date Fields and Methods, duration(), Duration Fields, Bases Global Functions

### Community 50 - "AI 3D Generators"
Cohesion: 0.36
Nodes (7): AI 3D Tools and Tips, ForgeGUI, .glb Import Limitation, Meshy, RefForge (Meshy pipeline app), Roblox Brain (Claude Code plugin), skill_clothing_roblox

### Community 51 - "UI Packs"
Cohesion: 0.25
Nodes (8): Brainrot Pack (325 models), UI Packs and Resources, Brainrot GUI (die), Check-UI-Clean-Roblox, Free Icon Pack v3.1 (Basic), Premium Backpack UI (die), Stud-UI-Clean-Roblox, ui-resources.com

### Community 53 - "fetch-x (sh)"
Cohesion: 0.57
Nodes (5): no_license(), relay(), require_relay(), fetch-x.sh script, die()

### Community 54 - "youtube-transcript (sh)"
Cohesion: 0.57
Nodes (5): no_license(), relay(), require_relay(), youtube-transcript.sh script, die()

### Community 55 - "Backlog & Prompt Library"
Cohesion: 0.43
Nodes (4): Prompt Library, Build a DataStore Service Prompt, Generate a UI Controller Prompt, Task Backlog

### Community 56 - "Video Breakdown Template"
Cohesion: 0.29
Nodes (6): Video Breakdown Template, Action Descriptions (input > feedback > result), Expected Luau Logic (Service/Controller/Shared), Timestamps Table, UI Hierarchy Template, Instance Hierarchy

### Community 57 - "Context Management"
Cohesion: 0.29
Nodes (4): Context Management Rules, Conflict Resolution, Discovery Before Reading, Session Continuity

### Community 58 - "fetch-x (ps1)"
Cohesion: 0.60
Nodes (5): Invoke-Relay(), NoLicense(), Die(), Read-Utf8Body(), RequireRelay()

### Community 59 - "youtube-transcript (ps1)"
Cohesion: 0.60
Nodes (5): Invoke-Relay(), NoLicense(), Die(), Read-Utf8Body(), RequireRelay()

### Community 60 - "Bases Skill"
Cohesion: 0.47
Nodes (4): Obsidian Bases Examples, Daily Notes Index Base, Task Tracker Base, Obsidian Bases Skill

### Community 61 - "Callouts Reference"
Cohesion: 0.50
Nodes (5): Callouts Reference, Built-in Callout Types and Aliases, Foldable Callout, Nested Callout, Callouts

### Community 62 - "One-Stud Kit"
Cohesion: 0.50
Nodes (5): 1-Stud Kit (Slopless Stud Scene Generator), .dc.html Stage Preview, MaterialVariants (Studs, Weld, Inlet), skills/one-stud, Staged Build Pipeline (blockout > landmarks > terrain > props > polish)

## Ambiguous Edges - Review These
- `The Squall` → `Wardens`  [AMBIGUOUS]
  Lore/World-Bible.md · relation: conceptually_related_to

## Knowledge Gaps
- **141 isolated node(s):** `Complex System Criteria`, `Refinery Passive Production Loop`, `Instance Hierarchy`, `E-001 Python Unavailable`, `E-002 Wikilink to Missing Note` (+136 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 289 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Master Index` connect `Runtime & Master Index` to `Economy & Progression Code`, `Engineering Rules & APIs`, `Crew Roles`, `Error Codes & Handling`, `Memory Management`, `GDD Hub & Metrics`, `Logger Module`, `Validation & Git Loop`, `Security Policy & Firewall`, `TDD & Jest-Lua`, `DataStore Session Locking`, `Workflow Rules`, `Tech Stack Versions`, `Agent Core Directives`, `Luau Architecture`, `Retro & Compaction`, `Token Optimization`, `CI/CD Pipelines`, `Copilot Skills`, `Active Working Memory`, `Remote Security Standards`, `CLAUDE.md Rules`, `Backlog & Prompt Library`, `Context Management`?**
  _High betweenness centrality (0.293) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `Master Index` (e.g. with `ADR-001: Unit Test Framework` and `CI/CD Pipelines`) actually correct?**
  _`Master Index` has 21 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Complex System Criteria`, `Refinery Passive Production Loop`, `Instance Hierarchy` to the rest of the system?**
  _141 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `SQL vs NoSQL Reference` be split into smaller, more focused modules?**
  _Cohesion score 0.06108597285067873 - nodes in this community are weakly interconnected._
- **Why does `GDD: Core Loop (Driftwrights)` connect `GDD Hub & Metrics` to `SQL vs NoSQL Reference`, `Runtime & Master Index`, `Multiplayer Design`, `Multi-Tier Progression`, `Crew Roles`, `Islands, Rep & Contracts`, `Expedition Session Loop`, `World Bible & Squall`, `Rewards & Co-op`, `Anti-Griefing & Telemetry`, `Nested Gameplay Loops`, `Economy Faucets & Sinks`, `Agent Core Directives`, `Luau Architecture`, `Currencies`, `Market Pricing & Risks`, `Token Optimization`, `Faction Politics`, `Market & Persistence Tuning`, `Active Working Memory`, `Remote Security Standards`, `CLAUDE.md Rules`, `Context Management`?**
  _High betweenness centrality (0.223) - this node is a cross-community bridge._
- **Should `Vault Tooling Scripts` be split into smaller, more focused modules?**
  _Cohesion score 0.05897435897435897 - nodes in this community are weakly interconnected._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `The Squall` and `Wardens`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._