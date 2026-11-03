# Graph Report - My Vault  (2026-11-03)

## Corpus Check
- 166 files · ~65,172 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 26 file(s) not represented in the graph (top: (none) 11, .rbxm 5, .toml 3)

## Summary
- 906 nodes · 1603 edges · 59 communities (56 shown, 3 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 203 edges (avg confidence: 0.87)
- Token cost: 368,242 input · 0 output

## Community Hubs (Navigation)
- Crew Controller & Matchmaking
- Blender to Roblox Pipeline
- SQL vs NoSQL Reference
- CI Pipeline YAML
- Competitive & Co-op Mechanics
- Graph Query Insights & Remotes
- Core Loop Hub & Economy
- Luau Architecture MOC
- API Standards & Engineering Rules
- Vault Lint Tool
- CLAUDE.md Rules & Working Memory
- DataStore Protocol & Templates
- Vault Search Tool
- Gear & Island Tiers
- Tech Stack & Data Schema
- Networking & Security MOC
- Game Systems & Community MOCs
- Logger Module
- EconomyManager Module
- Market, Level & Network Reqs
- Instance Hierarchy & Naming
- Core Loops & Mastery
- World Bible & Currencies
- Selene Luau Config
- TDD & Module Templates
- Reputation, Zones & NPCs
- Bug Tracker & Error Log
- Task Backlog & Maid
- Obsidian Markdown Skill
- ADR-001 & CI/CD
- Expedition Loop & Anti-Grief
- Session Structure & Relic Cores
- Engine Quirks & DataStore
- Token Optimization & Workflow
- Monetization & Compliance MOC
- UI/UX MOC
- Luau Tooling & Community Libs
- Git & Validation Loop
- JSON Canvas & External Docs
- Obsidian Bases Skill
- Mermaid & Memory Management
- Bases Global Functions
- Retention & Live Ops Risks
- Link Checker Tool
- Graphify Link Tool
- Copilot Plus Skills
- Engine & DataModel MOC
- Security Policy
- fetch-x Shell Script
- YouTube Transcript Shell
- Memory Compaction
- fetch-x PowerShell
- YouTube Transcript PowerShell
- Obsidian Embeds
- Bases Functions Reference
- Obsidian Callouts
- Selene Lint Hook

## God Nodes (most connected - your core abstractions)
1. `Driftwrights GDD: Core Loop (hub)` - 45 edges
2. `Task Backlog` - 30 edges
3. `Tech Stack` - 29 edges
4. `Security Standards` - 27 edges
5. `World Bible: Driftwrights` - 24 edges
6. `3.2 Expedition Session Loop` - 23 edges
7. `Luau Architecture` - 23 edges
8. `SQL vs NoSQL - Architectural Differences` - 22 edges
9. `5.1 Currencies & Resources` - 20 edges
10. `Agent Core Directives` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Server-Authoritative Movement/Loot/Inventory` --semantically_similar_to--> `Security Standards`  [INFERRED] [semantically similar]
  GDD/Core-Loop/Anti-Griefing-and-Fair-Play.md → System/Security-Standards.md
- `save (lock refresh/release)` --semantically_similar_to--> `MVCC`  [INFERRED] [semantically similar]
  System/DataStore-Protocol.md → References/SQL vs NoSQL - Architectural Differences.md
- `Server-Only HTTPS Integrations` --semantically_similar_to--> `Server-Authoritative Combat/Loot/Economy`  [INFERRED] [semantically similar]
  Integrations/API-Standards.md → GDD/Core-Loop/Network-and-Technical-Requirements.md
- `Session Locking (game.JobId, LOCK_TTL)` --semantically_similar_to--> `ACID Transactions`  [INFERRED] [semantically similar]
  System/DataStore-Protocol.md → References/SQL vs NoSQL - Architectural Differences.md
- `TemplateController.new()` --calls--> `Maid.new()`  [INFERRED]
  Templates/Luau-Controller-Boilerplate.luau → src/shared/Maid.luau

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Driftwright contract factions** — lore_faction_politics_driftwrights, lore_faction_politics_keel_union, lore_faction_politics_prism_circle, lore_faction_politics_choir_keepers, lore_faction_politics_undertow_compact [EXTRACTED 1.00]
- **World Bible lore concepts mapped to gameplay systems** — lore_world_bible_the_squall, lore_world_bible_relic_cores, lore_world_bible_aether, lore_world_bible_scrap, lore_world_bible_biome_depths, gdd_core_loop_expedition_session_loop, gdd_core_loop_currencies_and_resources [EXTRACTED 1.00]
- **Obsidian Markdown skill and its focused reference files** — copilot_skills_obsidian_markdown_skill, copilot_skills_obsidian_markdown_references_callouts, copilot_skills_obsidian_markdown_references_embeds, copilot_skills_obsidian_markdown_references_properties [EXTRACTED 1.00]
- **Block ID addressing for links and list embeds** — copilot_skills_obsidian_markdown_skill_block_references, copilot_skills_obsidian_markdown_skill_wikilinks, copilot_skills_obsidian_markdown_references_embeds_list_embed [INFERRED 0.85]
- **Driftwrights Design Pillars** — gdd_core_loop_design_pillars_push_your_luck, gdd_core_loop_design_pillars_better_together, gdd_core_loop_design_pillars_visible_growth, gdd_core_loop_design_pillars_fair_economy, gdd_core_loop_design_pillars_short_sessions_long_arcs [EXTRACTED 1.00]
- **Scrap Economy Balance Loop** — gdd_core_loop_faucets_and_sinks_faucets, gdd_core_loop_faucets_and_sinks_sinks, gdd_core_loop_faucets_and_sinks_sink_faucet_health_rule, gdd_core_loop_economy_telemetry_and_levers_economy_signals_levers, gdd_core_loop_durability_and_loss_durability_loss_rules, gdd_core_loop_faucets_and_sinks_market_tax [INFERRED 0.85]
- **Push-Your-Luck Risk System** — gdd_core_loop_expedition_session_loop_squall_timer, gdd_core_loop_expedition_session_loop_banking_beacon_anchors, gdd_core_loop_expedition_session_loop_extraction_outcomes, gdd_core_loop_durability_and_loss_durability_loss_rules, gdd_core_loop_design_pillars_push_your_luck [INFERRED 0.85]
- **Six-Tier Progression Layers** — gdd_core_loop_run_progression_relic_cores, gdd_core_loop_player_level, gdd_core_loop_reputation_and_zones, gdd_core_loop_mastery_and_prestige, gdd_core_loop_season_track, gdd_core_loop_multi_tier_progression [EXTRACTED 1.00]
- **Economy Price Controls & Sinks** — gdd_core_loop_player_market_market_rules, gdd_core_loop_npc_vendors_price_floor_and_ceiling, gdd_core_loop_reward_formulas_upgrade_cost_curve, gdd_core_loop_monetization_guardrails_no_pay_to_win_rule [INFERRED 0.85]
- **Scrap Reward Computation** — gdd_core_loop_reward_formulas_scrap_reward_formula, gdd_core_loop_reward_formulas_depth_multiplier, gdd_core_loop_reward_formulas_crew_bonus, gdd_core_loop_reward_formulas_loot_split [EXTRACTED 1.00]
- **Packet compression pipeline: bitmask, quantize into buffer, batched remote fire** — knowledge_03_networking_security___buffers_packet_compression_delta_encoding, knowledge_00_moc_moc_networking_security_bitwise_operators, knowledge_03_networking_security___buffers_packet_compression_quantization, knowledge_00_moc_moc_networking_security_buffer_library, knowledge_03_networking_security___buffers_packet_compression_batching, knowledge_00_moc_moc_networking_security_remoteevents_and_remotefunctions [EXTRACTED 1.00]
- **Shipping secure gameplay path** — knowledge_00_moc_moc_networking_security_server_authoritative_validation, knowledge_00_moc_moc_networking_security_rate_limiting, knowledge_00_moc_moc_networking_security_anti_cheat_patterns, knowledge_00_moc_moc_game_systems_session_locking [EXTRACTED 1.00]
- **Reference-driven Claude asset creation workflows** — references_discord_ui_design_ai_ui_workflow_tips_references_beat_prompts, references_discord_vfx_claude_vfx_prompt_workflow_interview_spec_build, references_discord_animations_claude_animation_workflow_blender_mcp_ik_rig, references_discord_3d_models_ai_3d_tools_and_tips_generators_beat_part_building, references_discord_3d_models_ai_3d_tools_and_tips_self_scoring_rubric [INFERRED 0.75]
- **Session-locked DataStore persistence flow** — system_datastore_protocol_withretry, system_datastore_protocol_load, system_datastore_protocol_save, system_datastore_protocol_bindtoclose_shutdown, system_datastore_protocol_session_locking [EXTRACTED 1.00]
- **Agent operating rule stack (priority order)** — system_agent_core_directives, system_context_management_rules, system_token_optimization, claude, state_active_working_memory [EXTRACTED 1.00]
- **Luau code standards set (architecture, memory, persistence, errors, performance, network)** — system_luau_architecture, system_memory_management, system_datastore_protocol, system_error_handling_protocols, system_performance_budgets, system_firewall_security [INFERRED 0.85]
- **Luau change pipeline: patch, validate, commit, update State** — system_workflow_rules_strict_code_output, workflows_validation_loop, workflows_git_automation_commit_order, workflows_memory_compaction [EXTRACTED 1.00]
- **Server-side remote validation pattern** — system_security_standards_client_is_hostile, system_security_standards_type_check_remote_args, system_security_standards_sanity_checks_cooldowns, system_security_standards_atomic_changes, system_security_policy_input_sanitization, system_remote_registry_intent_only_remotes [INFERRED 0.85]
- **Rokit-managed Luau toolchain** — system_tech_stack_rokit, system_tech_stack_rojo, system_tech_stack_luau_lsp, system_tech_stack_selene, system_tech_stack_wally, system_tech_stack_jest_lua [EXTRACTED 1.00]

## Communities (59 total, 3 thin omitted)

### Community 0 - "Crew Controller & Matchmaking"
Cohesion: 0.05
Nodes (30): Crew Panel UI State Machine (CrewController), 6.2 Crew Formation & Matchmaking, Matchmaking Factors (ping, Gear Score +/-30, depth, backfill), CrewController.emptyState(), CrewController.new(), CrewController.parseRole(), CrewController.parseState(), ProgressionService.sanitize() (+22 more)

### Community 1 - "Blender to Roblox Pipeline"
Cohesion: 0.06
Nodes (33): MOC: Blender to Roblox Pipeline, Mesh hard limits (20k tris, 1 material, 1 UV set), Pipeline: model, UV, texture, export, import, validate, place, AI 3D Tools and Tips, RefForge (Meshy pipeline), Roblox Brain plugin, Score-before-returning rubric, skill_clothing_roblox (+25 more)

### Community 2 - "SQL vs NoSQL Reference"
Cohesion: 0.07
Nodes (29): SQL vs NoSQL - Architectural Differences, ACID Transactions, B+tree Storage Engine, BASE (Eventual Consistency), CAP Theorem, Codd: A Relational Model of Data (1970), Consistency Models, Designing Data-Intensive Applications (Kleppmann) (+21 more)

### Community 3 - "CI Pipeline YAML"
Cohesion: 0.08
Nodes (33): runs-on, steps, environment, if, needs, runs-on, steps, environment (+25 more)

### Community 4 - "Competitive & Co-op Mechanics"
Cohesion: 0.08
Nodes (18): 6.7 Competitive Layer, Regatta (skiff racing, Season 2), Salvage Race (Season 3 candidate), 6.5 Cooperative Mechanics, Assist XP, Crew Pool Loot (30% split), Revive (4 s, 2.5 s Medic; 45 s downed timer), Shared Skiff (+10 more)

### Community 5 - "Graph Query Insights & Remotes"
Cohesion: 0.08
Nodes (19): Query: Why does Master Index connect Memory Compaction & Retro, Query: What connects the 179 isolated nodes, Doc-to-code gap (EconomyManager, ProgressionService, CrewController), Remote Registry, Crew* remotes (no server handler), CrewService (planned), ProgressionService, Remotes.luau DEFINITIONS (source of truth) (+11 more)

### Community 6 - "Core Loop Hub & Economy"
Cohesion: 0.12
Nodes (19): Refinery Passive Production Loop (example), Driftwrights GDD: Core Loop (hub), Scrap (soft currency, account-bound), Driftwrights (working title), 5.4 Durability & Loss, Repair Cost = ItemPower x 2 x missing_durability%, 5. Economy, 5.8 Economy Telemetry & Levers (+11 more)

### Community 7 - "Luau Architecture MOC"
Cohesion: 0.10
Nodes (22): Per-asset triangle/texture budgets, MOC: Luau Architecture (Driftwrights code), CrewController, EconomyManager, ErrorCodes, GDD: Crew Roles / Formation and Matchmaking, GDD: Economy / Currencies and Resources, GDD: Multi-Tier Progression (+14 more)

### Community 8 - "API Standards & Engineering Rules"
Cohesion: 0.11
Nodes (14): ADR Template, ADR Status Lifecycle, API Standards, GraphQL Rules (variables, errors array), Typed Payload Validation, Engineering Rules, Firewall Security, Endpoint Design Checklist (+6 more)

### Community 9 - "Vault Lint Tool"
Cohesion: 0.09
Nodes (18): args, assets, errors, { execSync }, files, fs, NEEDS_TLDR, NO_SCHEMA (+10 more)

### Community 10 - "CLAUDE.md Rules & Working Memory"
Cohesion: 0.15
Nodes (7): CLAUDE.md Vault Rules, Active Working Memory, Current State Block, Agent Core Directives, Vault Map, Context Management Rules, Master Index

### Community 11 - "DataStore Protocol & Templates"
Cohesion: 0.13
Nodes (15): Query: Why does GDD Core Loop connect Currencies to many communities, Video Breakdown Template, Action Descriptions (input > feedback > result), Expected Luau Logic (Service/Controller/Shared), Timestamps Table, UI Hierarchy Template, Instance Hierarchy, T-021 ProgressionService DataStore-Protocol upgrade (+7 more)

### Community 12 - "Vault Search Tool"
Cohesion: 0.11
Nodes (21): args, avgLen, df, docs, fallbackSummary(), FIELD_WEIGHT, files, fs (+13 more)

### Community 13 - "Gear & Island Tiers"
Cohesion: 0.16
Nodes (18): Materials (Rustplate, Stormglass, Aethersteel; tradeable), 4.3 Gear Tiers, Gear Score (average Item Power), Gear Tier Ladder (Scrapforged to Squall-born), 4.4 Island Tiers, Crew Island (shared base), Island Tier Ladder (T1 Outpost to T5 Stormspire), Multi-Tier Progression (+10 more)

### Community 14 - "Tech Stack & Data Schema"
Cohesion: 0.14
Nodes (15): Tech Stack, Native DataStoreService with own session lock, Jest-Lua 3.10.0, luau-lsp 1.70.1, Luau --!strict (approved language), MemoryStoreService (planned), Planned stores (CrewData_v1, Purchases_v1, Market, Matchmaking), DataStore PlayerProgression_v1 (Profile schema) (+7 more)

### Community 15 - "Networking & Security MOC"
Cohesion: 0.20
Nodes (13): MOC: Networking, Security & Buffers, Bitwise Operators (bit32), Buffer Library, RemoteEvents and RemoteFunctions, Suggested Path: Shipping Secure Gameplay, Bitwise Operators, bit32 library, Packed flag fields (bit32.extract/replace) (+5 more)

### Community 16 - "Game Systems & Community MOCs"
Cohesion: 0.20
Nodes (17): MOC: Resource Hub & Community, MOC: Game Systems & Algorithms, Behavior Trees, Hitbox Detection, PathfindingService, Procedural Generation (math.noise fBm), Raycasting (workspace:Raycast), MOC: Luau Core & Compiler (+9 more)

### Community 17 - "Logger Module"
Cohesion: 0.18
Nodes (15): defaultSink(), isThrottled(), Logger.configure(), Logger.Critical(), Logger.Debug(), Logger._emit(), Logger.Error(), Logger.Info() (+7 more)

### Community 18 - "EconomyManager Module"
Cohesion: 0.18
Nodes (11): EconomyManager.canDirectTrade(), EconomyManager.canSpend(), EconomyManager.canUseMarket(), EconomyManager.grantableEarn(), EconomyManager.isPriceInBand(), EconomyManager.npcBuyPrice(), EconomyManager.npcSellBackPrice(), EconomyManager.registerMaterial() (+3 more)

### Community 19 - "Market, Level & Network Reqs"
Cohesion: 0.18
Nodes (13): Network & Technical Requirements, Reconnect Window (120 s), Player Level, XP Curve round(250 x L^1.45), Player Market, Account Age + Level 10 Trade Gate, Reward Formulas, Crew Bonus (+8% per extra member) (+5 more)

### Community 20 - "Instance Hierarchy & Naming"
Cohesion: 0.19
Nodes (8): Instance Hierarchy, Asset Locations (ReplicatedStorage/ServerStorage/Workspace.Map/Runtime), Asset Import Checklist, Asset Naming Conventions, Asset Prefixes (MDL, MSH, TEX, MAT, UI, SFX, MUS, AMB, ANM, VFX), Audio Naming SFX_<Source>_<Action>_<NN>, Instance & Code Naming (Att*, *Service, Remotes <Domain><Action>), Asset Name Validation Regex

### Community 21 - "Core Loops & Mastery"
Cohesion: 0.13
Nodes (9): 3. Core Gameplay Loops, Mastery & Prestige, Role Mastery, Meta Loop, Crafting & Upgrading Gear, Island Building, Moment-to-Moment Loop, Salvage Lens (+1 more)

### Community 22 - "World Bible & Currencies"
Cohesion: 0.17
Nodes (15): 5.1 Currencies & Resources, Blueprint Fragments, Crew Tokens (2,000/week cap), World Bible: Driftwrights, Aether, Beacon Anchors, Cloud Sea, Driftwrights (+7 more)

### Community 23 - "Selene Luau Config"
Cohesion: 0.17
Nodes (15): required, type, base, args, deprecated, message, replace, globals (+7 more)

### Community 24 - "TDD & Module Templates"
Cohesion: 0.14
Nodes (11): Adding a Remote procedure, MCP: Roblox_Studio and ForgeGUI, Luau Service/Controller boilerplate templates, Luau Module Note Template, Init/Start module lifecycle API, TDD Standards, Definition of Done (new feature), tests/ mirrors src/ file layout (+3 more)

### Community 25 - "Reputation, Zones & NPCs"
Cohesion: 0.21
Nodes (11): Reputation & Zones, Biomes (Rustreach, Glasswind, Hollow Choir, Undertow), Eye Wall Biome, Faction Reputation Ranks 1-7, Midstorm Biome, NPC Profiles, Conditional Dialogue Lines (Rep rank / Island Tier / first meeting), DialogueController (+3 more)

### Community 26 - "Bug Tracker & Error Log"
Cohesion: 0.17
Nodes (11): Bug Tracker, Bug Entry Template (B-###), Regression Patterns, Bug Severity Levels (Critical/Major/Minor), Error Resolution Log, E-001 Python Unavailable, E-002 Wikilink to Missing Note, Error Entry Template (+3 more)

### Community 27 - "Task Backlog & Maid"
Cohesion: 0.17
Nodes (6): Task Backlog, T-045 TL;DR note standard, Spec Note Template, TL;DR Section, FakeDataStore.new(), maybeFail()

### Community 28 - "Obsidian Markdown Skill"
Cohesion: 0.24
Nodes (9): Properties Reference, Link Property (Quoted Wikilink), Obsidian Markdown Skill, Obsidian Comments (%%), Embeds, Inline Nested Tags, kepano/obsidian-skills, Properties (YAML Frontmatter) (+1 more)

### Community 29 - "ADR-001 & CI/CD"
Cohesion: 0.20
Nodes (10): ADR-001: Unit Test Framework, Custom Test Runner (rejected), Jest-Lua, TestEZ (rejected), CI/CD Pipelines, Environments dev/staging/prod, Release via Open Cloud Place Publishing, ROBLOX_API_KEY CI Secret (+2 more)

### Community 30 - "Expedition Loop & Anti-Grief"
Cohesion: 0.26
Nodes (11): 6.8 Anti-Griefing & Fair Play, Anti-RMT (price bands, trade limits, bind-on-craft), Quitter Penalties & Rising Matchmaking Cooldown, Vote-Kick (Prep/Shallows only), 3.2 Expedition Session Loop, Expedition Phases (Prep, Launch, Shallows, Midstorm, Eye Wall, Extract, Debrief), Depth 3: Eye Wall, Depth 2: Midstorm (+3 more)

### Community 31 - "Session Structure & Relic Cores"
Cohesion: 0.17
Nodes (7): Interest Management (~250 studs), Run Progression (Relic Cores), Session Structure, The Anchorage Hub (24 players), Warden Hunt, Crews (Guilds), Relic Cores

### Community 32 - "Engine Quirks & DataStore"
Cohesion: 0.24
Nodes (11): Network Ownership, DataStoreService (4 MB/key), Session Locking, UnreliableRemoteEvent (~900-byte limit), Engine Quirks, BindToClose ~30 s limit and DataStore key cooldown, Deferred Signal Behavior (Workspace.SignalBehavior), No __gc on tables in Luau (+3 more)

### Community 33 - "Token Optimization & Workflow"
Cohesion: 0.20
Nodes (6): T-044 Token diet (CLAUDE.md slimming), Token Optimization, Token Anti-Patterns, Read Sizing, Tool Selection table, Workflow Rules

### Community 34 - "Monetization & Compliance MOC"
Cohesion: 0.24
Nodes (11): MOC: Monetization, Analytics & Compliance, Badges (BadgeService:AwardBadge), Developer Products (ProcessReceipt), DevEx, Game Passes, MarketplaceService, Open Cloud APIs, Policy and Compliance (PolicyService) (+3 more)

### Community 35 - "UI/UX MOC"
Cohesion: 0.27
Nodes (10): MOC: UI/UX & Component-Driven Design, CanvasGroup, Fusion (declarative reactive UI), TweenService, UI Scaling and Layout (Scale over Offset), ViewportFrames, Rojo, Service side mapping to src/server, src/client, src/shared (+2 more)

### Community 36 - "Luau Tooling & Community Libs"
Cohesion: 0.20
Nodes (9): Luau Language Server, luau-lsp (JohnnyMorganz), luau-lsp analyze (headless CI), Community Modules, Buffer networking libs (ByteNet, Blink, Zap), Trove / Janitor cleanup libraries, Luau RFCs, Luau RFC process (luau-lang/rfcs) (+1 more)

### Community 37 - "Git & Validation Loop"
Cohesion: 0.24
Nodes (5): T-039 Rokit toolchain + first Validation-Loop run, Git Automation, [Action]: [Brief description] commit format, Validation Loop, globalTypes.d.luau

### Community 38 - "JSON Canvas & External Docs"
Cohesion: 0.27
Nodes (8): JSON Canvas Examples, Connected Notes Example, Grouped Board Example, JSON Canvas Skill, JSON Canvas 1.0, External Documentation, Copilot Skills Docs, Wally DevPackages (chalk, promise)

### Community 39 - "Obsidian Bases Skill"
Cohesion: 0.24
Nodes (6): kepano/obsidian-skills, Obsidian Bases Examples, Daily Notes Index Base, Task Tracker Base, Obsidian Bases Skill, kepano/obsidian-skills

### Community 40 - "Mermaid & Memory Management"
Cohesion: 0.27
Nodes (8): Mermaid Guidelines, Complexity Criteria (3+ states, realtime loops, client-server, failure branches), Mermaid Diagram Types by Use, Memory Management, Maid (cleanup task container), Maid.Clean, Player-Keyed Table Leak, Cleanup on PlayerRemoving

### Community 41 - "Bases Global Functions"
Cohesion: 0.22
Nodes (6): date(), Date Fields and Methods, duration(), Duration Fields, Bases Global Functions, Property Types

### Community 42 - "Retention & Live Ops Risks"
Cohesion: 0.22
Nodes (7): Contracts Board, Retention & Live Ops, Community Goals, Daily (3) / Weekly (5) Contracts, Rich Vein Weekends, Storm Modifiers, Risks & Open Questions

### Community 43 - "Link Checker Tool"
Cohesion: 0.22
Nodes (4): files, fs, notes, path

### Community 44 - "Graphify Link Tool"
Cohesion: 0.22
Nodes (7): alive, cp, dir, fs, notes, path, vault

### Community 45 - "Copilot Plus Skills"
Cohesion: 0.29
Nodes (6): copilot-fetch-x Skill, Copilot Plus License, fetch-x.sh / fetch-x.cmd, copilot-youtube-transcript Skill, Copilot Plus License, youtube-transcript.sh / .cmd

### Community 46 - "Engine & DataModel MOC"
Cohesion: 0.39
Nodes (7): MOC: Engine & DataModel, Physics and Constraints (mover constraints), Rendering Pipeline (Lighting.Technology), Replication Model, Task Scheduler (frame order), Suggested Path: New to the Stack, Services and GetService

### Community 47 - "Security Policy"
Cohesion: 0.29
Nodes (4): Security Policy, Secrets Store (HttpService:GetSecret), TextService FilterStringAsync, Coverage Expectations

### Community 48 - "fetch-x Shell Script"
Cohesion: 0.57
Nodes (5): no_license(), relay(), require_relay(), fetch-x.sh script, die()

### Community 49 - "YouTube Transcript Shell"
Cohesion: 0.57
Nodes (5): no_license(), relay(), require_relay(), youtube-transcript.sh script, die()

### Community 50 - "Memory Compaction"
Cohesion: 0.38
Nodes (4): Long Term Memory, Memory Compaction, Compaction procedure (collect, summarize, append, clear), Reset Active Working State

### Community 51 - "fetch-x PowerShell"
Cohesion: 0.60
Nodes (5): Invoke-Relay(), NoLicense(), Die(), Read-Utf8Body(), RequireRelay()

### Community 52 - "YouTube Transcript PowerShell"
Cohesion: 0.60
Nodes (5): Invoke-Relay(), NoLicense(), Die(), Read-Utf8Body(), RequireRelay()

### Community 53 - "Obsidian Embeds"
Cohesion: 0.33
Nodes (6): Embeds Reference, Image Embed Sizing, List Embed via Block ID, Audio and Video Embed, PDF Embed (page/height), Block References and Block IDs

### Community 54 - "Bases Functions Reference"
Cohesion: 0.40
Nodes (5): Bases Functions Reference, Bases Common Methods, File Methods (hasTag, hasProperty, inFolder), Embedded Search Query Block, Reserved Properties (tags, aliases, cssclasses)

### Community 55 - "Obsidian Callouts"
Cohesion: 0.50
Nodes (5): Callouts Reference, Built-in Callout Types and Aliases, Foldable Callout, Nested Callout, Callouts

## Ambiguous Edges - Review These
- `The Squall` → `Wardens`  [AMBIGUOUS]
  Lore/World-Bible.md · relation: conceptually_related_to
- `Account Age + Level 10 Trade Gate` → `Mentorship & Crew Tokens`  [AMBIGUOUS]
  GDD/Core-Loop/Social-and-Persistent-Multiplayer.md · relation: conceptually_related_to

## Knowledge Gaps
- **115 isolated node(s):** `ADR Status Lifecycle`, `luau-lsp analyze (headless CI)`, `Trove / Janitor cleanup libraries`, `Luau RFC process (luau-lang/rfcs)`, `Shipped RFCs (string interpolation, generalized iteration, buffer, vector, native attrs, new type solver)` (+110 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 270 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `External Documentation` connect `JSON Canvas & External Docs` to `Luau Tooling & Community Libs`, `Obsidian Bases Skill`, `CLAUDE.md Rules & Working Memory`, `Copilot Plus Skills`, `Game Systems & Community MOCs`, `Bases Functions Reference`, `Obsidian Callouts`?**
  _High betweenness centrality (0.242) - this node is a cross-community bridge._
- **What connects `ADR Status Lifecycle`, `luau-lsp analyze (headless CI)`, `Trove / Janitor cleanup libraries` to the rest of the system?**
  _115 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Crew Controller & Matchmaking` be split into smaller, more focused modules?**
  _Cohesion score 0.05137844611528822 - nodes in this community are weakly interconnected._
- **Why does `Master Index` connect `CLAUDE.md Rules & Working Memory` to `Token Optimization & Workflow`, `SQL vs NoSQL Reference`, `JSON Canvas & External Docs`, `API Standards & Engineering Rules`, `Mermaid & Memory Management`, `DataStore Protocol & Templates`?**
  _High betweenness centrality (0.237) - this node is a cross-community bridge._
- **Should `Blender to Roblox Pipeline` be split into smaller, more focused modules?**
  _Cohesion score 0.06477732793522267 - nodes in this community are weakly interconnected._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `The Squall` and `Wardens`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **What is the exact relationship between `Account Age + Level 10 Trade Gate` and `Mentorship & Crew Tokens`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._