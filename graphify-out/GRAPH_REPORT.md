# Graph Report - Obsidian Vault  (2026-11-02)

## Corpus Check
- 6 files · ~51,787 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 728 nodes · 1301 edges · 51 communities (42 shown, 9 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 92 edges (avg confidence: 0.86)
- Token cost: 89,619 input · 0 output

## Community Hubs (Navigation)
- Maid & Controller Template
- Link Checker Script
- Logger Module
- Rojo Runtime Entrypoints
- ErrorCodes Module
- EconomyManager Module
- fetch-x Shell Script
- Transcript Shell Script
- CI Pipeline Template
- fetch-x PowerShell Script
- Transcript PowerShell Script
- TDD Standards
- Luau Architecture & Templates
- Overview & Monetization
- Multi-Tier Progression
- Bug & Error Logs
- Tech Stack & Data Schemas
- Faucets, Sinks & Risks
- Meta Loop & Reputation
- Firewall Security
- Faction Politics
- Driftwrights GDD Hub
- Asset Pipeline Conventions
- Obsidian Markdown Skill
- Gear Tiers
- Moment-to-Moment Loop
- Embeds & Bases Methods
- Testing & Deployment
- NPC Vendors & Rewards
- API Standards
- Error Handling Protocols
- SQL vs NoSQL Reference
- JSON Canvas Skill
- Obsidian Bases Skill
- Bases Functions
- Copilot Relay Skills
- Live Ops Hooks
- Task Backlog & Modules
- Performance Budgets
- Season Track & Monetization
- Context Management Rules
- Engineering Rules
- Token Optimization
- Link Integrity & Verification
- Callouts Reference
- Anti-Griefing & Run Progression
- Economy Currencies & Sinks
- Vault Rules (CLAUDE.md)
- Memory & State Notes

## God Nodes (most connected - your core abstractions)
1. `GDD - Core Loop (Driftwrights)` - 54 edges
2. `Task Backlog` - 50 edges
3. `Tech Stack` - 37 edges
4. `Master Index` - 32 edges
5. `Luau Architecture` - 31 edges
6. `Security Standards` - 31 edges
7. `Agent Core Directives` - 25 edges
8. `Memory Management` - 25 edges
9. `DataStore Protocol` - 25 edges
10. `Validation Loop` - 23 edges

## Surprising Connections (you probably didn't know these)
- `Regression Patterns` --semantically_similar_to--> `Known Patterns`  [INFERRED] [semantically similar]
  QA/Bug-Tracker.md → State/Error-Resolution-Log.md
- `Reading Rules` --semantically_similar_to--> `Frontmatter & Tag-First Discovery`  [INFERRED] [semantically similar]
  System/Agent-Core-Directives.md → CLAUDE.md
- `Missing Tooling Fallback` --references--> `Rokit`  [INFERRED]
  Workflows/Validation-Loop.md → System/Tech-Stack.md
- `Exponential Backoff Retry` --semantically_similar_to--> `withRetry`  [INFERRED] [semantically similar]
  Integrations/API-Standards.md → System/DataStore-Protocol.md
- `TemplateController.new()` --calls--> `Maid.new()`  [INFERRED]
  Templates/Luau-Controller-Boilerplate.luau → src/shared/Maid.luau

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Crew Soft Roles** — gdd_core_loop_crew_roles_cutter, gdd_core_loop_crew_roles_warden_breaker, gdd_core_loop_crew_roles_rigger, gdd_core_loop_crew_roles_medic_mechanic, gdd_core_loop_crew_roles_navigator [EXTRACTED 1.00]
- **DataStore persistence safety pattern** — system_datastore_protocol_session_locking, system_datastore_protocol_withretry, system_datastore_protocol_bindtoclose_shutdown_save, system_datastore_protocol_never_save_unloaded_data [EXTRACTED 1.00]
- **Layered security standards (policy, remotes, firewall)** — system_security_policy, system_security_standards, system_firewall_security, system_security_policy_security_sanity_check, system_firewall_security_endpoint_design_checklist [EXTRACTED 1.00]
- **Validate -> Commit -> Update State pipeline** — workflows_validation_loop_validation_checks, workflows_validation_loop_fix_loop, workflows_git_automation_commit_after_validation, state_active_working_memory [EXTRACTED 1.00]
- **Runtime-driven Service/Controller lifecycle** — system_luau_architecture_runtime_bootstrap, system_luau_architecture_init_start_lifecycle, system_luau_architecture_service, system_luau_architecture_controller, system_luau_architecture_remotes_folder [EXTRACTED 1.00]
- **Agent Rule Priority Hierarchy** — claude, system_agent_core_directives, system_context_management_rules, system_token_optimization, state_active_working_memory [EXTRACTED 1.00]
- **Agent State Notes** — state_active_working_memory, state_task_backlog, state_error_resolution_log, state_long_term_memory [EXTRACTED 1.00]
- **Faction-to-Biome Pairing** — lore_faction_politics_keel_union, lore_faction_politics_prism_circle, lore_faction_politics_choir_keepers, lore_faction_politics_undertow_compact, lore_world_bible_rustreach, lore_world_bible_glasswind, lore_world_bible_hollow_choir, lore_world_bible_undertow [EXTRACTED 1.00]
- **Multi-Tier Progression Layers** — gdd_core_loop_run_progression_relic_cores, gdd_core_loop_multi_tier_progression_player_level, gdd_core_loop_gear_tiers, gdd_core_loop_island_tiers, gdd_core_loop_reputation_and_zones, gdd_core_loop_multi_tier_progression_mastery_prestige, gdd_core_loop_season_track [EXTRACTED 1.00]
- **Obsidian Markdown skill and its focused reference files** — copilot_skills_obsidian_markdown_skill, copilot_skills_obsidian_markdown_references_callouts, copilot_skills_obsidian_markdown_references_embeds, copilot_skills_obsidian_markdown_references_properties [EXTRACTED 1.00]
- **Economy Integrity & Anti-Exploit Controls** — gdd_core_loop_anti_griefing_and_fair_play_rmt_bot_controls, gdd_core_loop_anti_griefing_and_fair_play_server_authoritative_validation, gdd_core_loop_economy_telemetry_and_levers_scrap_concentration_alert, gdd_core_loop_risks_and_open_questions_market_manipulation_risk, gdd_core_loop_faucets_and_sinks_market_tax [INFERRED 0.75]
- **Block ID addressing for links and list embeds** — copilot_skills_obsidian_markdown_skill_block_references, copilot_skills_obsidian_markdown_skill_wikilinks, copilot_skills_obsidian_markdown_references_embeds_list_embed [INFERRED 0.85]
- **Economy Sink/Faucet Health Loop** — gdd_core_loop_faucets_and_sinks_health_rule, gdd_core_loop_economy_telemetry_and_levers_sink_faucet_ratio_lever, gdd_core_loop_key_metrics_and_telemetry_sink_faucet_ratio_target, gdd_core_loop_risks_and_open_questions_economy_inflation_risk, gdd_core_loop_faucets_and_sinks_sinks [INFERRED 0.85]
- **Expedition Risk/Reward Loop** — gdd_core_loop_expedition_session_loop_squall_timer, gdd_core_loop_expedition_session_loop_banking, gdd_core_loop_expedition_session_loop_extraction_outcomes, gdd_core_loop_design_pillars_push_your_luck, gdd_core_loop_durability_and_loss_repair_cost_formula [INFERRED 0.85]
- **Market Price Controls** — gdd_core_loop_npc_vendors_sell_back, gdd_core_loop_npc_vendors_npc_buy, gdd_core_loop_player_market_price_bands, gdd_core_loop_player_market_sale_tax [INFERRED 0.85]
- **Test & Release Pipeline** — decisions_adr_001_unit_test_framework_jest_lua, deployment_ci_cd_pipelines_test_stage, workflows_validation_loop, testing_tdd_standards, deployment_ci_cd_pipelines_release [INFERRED 0.85]
- **Token-Saving Lookup Rules** — claude_startup_protocol, claude_index_first_lookup, claude_frontmatter_tag_first_discovery, claude_strict_traversal_rule, claude_graph_traversal_rule [INFERRED 0.85]
- **Progression milestone gates (Island, Gear, Rep, Level)** — gdd_core_loop_progression_pacing_targets_pacing_targets, gdd_core_loop_island_tiers_island_tier_ladder, gdd_core_loop_gear_tiers_gear_tier_table, gdd_core_loop_reputation_and_zones_rep_ranks, gdd_core_loop_player_level_level_unlocks [EXTRACTED 1.00]
- **Zone depth ladder (Shallows, Midstorm, Eye Wall)** — gdd_core_loop_gear_tiers_shallows, gdd_core_loop_gear_tiers_midstorm, gdd_core_loop_gear_tiers_eye_wall, gdd_core_loop_gear_tiers_gear_score [EXTRACTED 1.00]

## Communities (51 total, 9 thin omitted)

### Community 1 - "Maid & Controller Template"
Cohesion: 0.06
Nodes (21): CrewController.emptyState(), CrewController.new(), CrewController.parseRole(), CrewController.parseState(), Maid.new(), TemplateController._buildUi(), TemplateController.Init(), TemplateController.new() (+13 more)

### Community 10 - "Link Checker Script"
Cohesion: 0.11
Nodes (11): files, fs, notes, path, alive, cp, dir, fs (+3 more)

### Community 17 - "Logger Module"
Cohesion: 0.21
Nodes (13): defaultSink(), isThrottled(), Logger.configure(), Logger.Critical(), Logger.Debug(), Logger._emit(), Logger.Error(), Logger.Info() (+5 more)

### Community 20 - "Rojo Runtime Entrypoints"
Cohesion: 0.15
Nodes (4): FakeDataStore.new(), maybeFail(), FakePlayer.new(), newPlayer()

### Community 37 - "ErrorCodes Module"
Cohesion: 0.43
Nodes (4): ErrorCodes.fail(), ErrorCodes.get(), ErrorCodes.isRetryable(), ErrorCodes.publicMessage()

### Community 6 - "EconomyManager Module"
Cohesion: 0.14
Nodes (15): ProgressionService.sanitize(), ProgressionService.validateIslandTier(), toNonNegativeInt(), EconomyManager.canDirectTrade(), EconomyManager.canSpend(), EconomyManager.canUseMarket(), EconomyManager.grantableEarn(), EconomyManager.isPriceInBand() (+7 more)

### Community 34 - "fetch-x Shell Script"
Cohesion: 0.57
Nodes (5): no_license(), relay(), require_relay(), fetch-x.sh script, die()

### Community 35 - "Transcript Shell Script"
Cohesion: 0.57
Nodes (5): no_license(), relay(), require_relay(), youtube-transcript.sh script, die()

### Community 4 - "CI Pipeline Template"
Cohesion: 0.08
Nodes (33): runs-on, steps, environment, if, needs, runs-on, steps, environment (+25 more)

### Community 40 - "fetch-x PowerShell Script"
Cohesion: 0.60
Nodes (5): Invoke-Relay(), NoLicense(), Die(), Read-Utf8Body(), RequireRelay()

### Community 41 - "Transcript PowerShell Script"
Cohesion: 0.60
Nodes (5): Invoke-Relay(), NoLicense(), Die(), Read-Utf8Body(), RequireRelay()

### Community 0 - "Luau Architecture & Templates"
Cohesion: 0.06
Nodes (34): BindToClose Shutdown Save, LOCK_TTL, ExampleController, ExampleService, Maid (cleanup container), Sell Remote Reference Handler, Complex System Criteria, Refinery Passive Production Loop (+26 more)

### Community 11 - "Overview & Monetization"
Cohesion: 0.18
Nodes (10): Query: Why does GDD Core Loop connect Currencies to many communities, Driftwrights (working title), Season Premium Track, Vault Map, GDD - Core Loop (Driftwrights), 1. Overview, 5.7 Monetization Guardrails, NPC Profiles (+2 more)

### Community 12 - "Multi-Tier Progression"
Cohesion: 0.17
Nodes (11): Island Tier Ladder (Outpost to Stormspire), Skyport (fast-travel), Squall Lightning Rod (weekly bonus), Level Unlocks, XP Curve (250 x L^1.45), Progression Pacing Targets, NPC Profile Template, 4.4 Island Tiers (+3 more)

### Community 13 - "Bug & Error Logs"
Cohesion: 0.15
Nodes (12): Bug Entry Template, Bug Severity Levels, Regression Patterns, E-001 Python Unavailable, E-002 Wikilink to Missing Note, Error Entry Template, Known Patterns, Bug Tracker (+4 more)

### Community 14 - "Tech Stack & Data Schemas"
Cohesion: 0.18
Nodes (12): Envelope (session lock), DataStore PlayerProgression_v1, Profile Type, Jest-Lua, luau-lsp, MCP: ForgeGUI, MCP: Roblox_Studio, Rojo (+4 more)

### Community 15 - "Faucets, Sinks & Risks"
Cohesion: 0.12
Nodes (4): Crew Panel UI State Machine, Crew Island, 9. Risks & Open Questions, 6.1 Session Structure

### Community 16 - "Meta Loop & Reputation"
Cohesion: 0.15
Nodes (14): Three Nested Loops, Collapse State, Expedition Phases (Prep to Debrief), Extraction Outcomes, Biomes (Rustreach, Glasswind, Hollow Choir, Undertow), Faction Contracts, Faction Reputation, Biome Depths (Shallows, Midstorm, Eye Wall) (+6 more)

### Community 19 - "Faction Politics"
Cohesion: 0.20
Nodes (13): The Choir Keepers, The Keel Union, The Prism Circle, Faction Rank Titles, The Undertow Compact, Beacon Anchors, Driftwrights, Hollow Choir (+5 more)

### Community 2 - "Driftwrights GDD Hub"
Cohesion: 0.05
Nodes (35): Regatta, Salvage Race, Assist XP, Crew Pool Loot, Pings & Quick Chat, Revive, Shared Skiff, Tethered Haul (+27 more)

### Community 21 - "Asset Pipeline Conventions"
Cohesion: 0.20
Nodes (12): Asset Locations, Import Checklist, Physics Assemblies, Rigged Models, Standard Model Layout, Core Naming Pattern (Prefix_Name_Variant), Instance & Code Naming, Meshes & Textures Naming (+4 more)

### Community 22 - "Obsidian Markdown Skill"
Cohesion: 0.24
Nodes (9): Link Property (Quoted Wikilink), Obsidian Comments (%%), Embeds, Inline Nested Tags, kepano/obsidian-skills, Properties (YAML Frontmatter), Wikilinks, Properties Reference (+1 more)

### Community 23 - "Gear Tiers"
Cohesion: 0.24
Nodes (10): Gear Crafting Stations, Eye Wall Zone Depth, Gear Score, Gear Slots, Gear Tier Ladder (Scrapforged to Squall-born), Midstorm Zone Depth, Upgrade Levels +0 to +5, Reputation Ranks 1-7 (+2 more)

### Community 24 - "Moment-to-Moment Loop"
Cohesion: 0.18
Nodes (10): Act, Banking to Skiff, Core Verbs, Haul Inventory, Moment-to-Moment Loop (5-30s), Pocket, Salvage Lens, Spot (+2 more)

### Community 25 - "Embeds & Bases Methods"
Cohesion: 0.20
Nodes (10): File Methods (hasTag, hasProperty, inFolder), Bases Common Methods, Image Embed Sizing, List Embed via Block ID, Audio and Video Embed, PDF Embed (page/height), Embedded Search Query Block, Reserved Properties (tags, aliases, cssclasses) (+2 more)

### Community 26 - "Testing & Deployment"
Cohesion: 0.24
Nodes (10): Jest-Lua, TestEZ, Rojo Build Stage, Deployment Environments (dev/staging/prod), Release via Open Cloud, ROBLOX_API_KEY Secret, Rollback Procedure, Blocking Test Stage (+2 more)

### Community 27 - "NPC Vendors & Rewards"
Cohesion: 0.20
Nodes (8): Loot Split, Reconnect Window, Sink Faucet Target, Upgrade Cost Formula, Wipe Insurance, XP Curve, 5.6 NPC Vendors, Tuning Reference

### Community 28 - "API Standards"
Cohesion: 0.20
Nodes (4): withRetry, HTTP Rate Limit 500 per Minute, New Integration Checklist, API Standards

### Community 29 - "Error Handling Protocols"
Cohesion: 0.20
Nodes (8): ErrorCodes Module, Logger Module, Result Type, Custom Error Codes, Log Throttling, Severity Levels, Structured Log Format, Error Handling Protocols

### Community 3 - "SQL vs NoSQL Reference"
Cohesion: 0.06
Nodes (30): ACID Transactional Market Store, Client Prediction (movement, grapple), Cross-Play, Interest Management (~250 studs), Persistence (save on debrief, atomic market), Reconnect within 120s, Tick Rate (30 Hz / 10-20 Hz), Direct Player-to-Player Trade (+22 more)

### Community 30 - "JSON Canvas Skill"
Cohesion: 0.28
Nodes (5): Connected Notes Example, Grouped Board Example, JSON Canvas 1.0, JSON Canvas Examples, JSON Canvas Skill

### Community 31 - "Obsidian Bases Skill"
Cohesion: 0.28
Nodes (7): Daily Notes Index Base, Task Tracker Base, kepano/obsidian-skills, kepano/obsidian-skills, Obsidian Bases Examples, Bases Functions Reference, Obsidian Bases Skill

### Community 32 - "Bases Functions"
Cohesion: 0.22
Nodes (6): date(), duration(), Date Fields and Methods, Duration Fields, Bases Global Functions, Property Types

### Community 33 - "Copilot Relay Skills"
Cohesion: 0.29
Nodes (6): fetch-x.sh / fetch-x.cmd, youtube-transcript.sh / .cmd, Copilot Plus License, Copilot Plus License, copilot-fetch-x Skill, copilot-youtube-transcript Skill

### Community 36 - "Live Ops Hooks"
Cohesion: 0.29
Nodes (6): Community Goals, Daily Contracts, Rich Vein Weekends, Storm Modifiers, Weekly Contracts, 7. Retention & Live Ops Hooks

### Community 38 - "Task Backlog & Modules"
Cohesion: 0.29
Nodes (7): CrewController, EconomyManager, Maid Module, ProgressionService, Remotes Registry, Backlog SOP, Task Backlog

### Community 43 - "Context Management Rules"
Cohesion: 0.33
Nodes (4): Conflict Resolution, Discovery Before Reading, Session Continuity, Context Management Rules

### Community 44 - "Engineering Rules"
Cohesion: 0.33
Nodes (4): Performance Budget Rule, Security Sanity-Check Rule, Testing Requirement, Engineering Rules

### Community 48 - "Callouts Reference"
Cohesion: 0.50
Nodes (5): Built-in Callout Types and Aliases, Foldable Callout, Nested Callout, Callouts, Callouts Reference

### Community 5 - "Anti-Griefing & Run Progression"
Cohesion: 0.09
Nodes (6): Shallows Zone Depth, Relic Cores, 6.8 Anti-Griefing & Fair Play, 5.8 Economy Telemetry & Levers, 8. Key Metrics & Telemetry, 4.1 Run Progression (Relic Cores)

### Community 7 - "Economy Currencies & Sinks"
Cohesion: 0.13
Nodes (8): Query: What connects the 179 isolated nodes, Aether, Scrap, 5.1 Currencies & Resources, 5.4 Durability & Loss, 5. Economy, 5.2 Faucets & Sinks, 5.3 Reward Formulas

### Community 9 - "Memory & State Notes"
Cohesion: 0.19
Nodes (10): Query: Why does Master Index connect Memory Compaction to many communities, ADR Status Lifecycle, Current State, ADR Template, Active Working Memory, Long Term Memory, External Documentation, Master Index (+2 more)

## Ambiguous Edges - Review These
- `The Squall` → `Wardens`  [AMBIGUOUS]
  Lore/World-Bible.md · relation: conceptually_related_to

## Knowledge Gaps
- **131 isolated node(s):** `CrewController`, `EconomyManager`, `Maid Module`, `ProgressionService`, `Remotes Registry` (+126 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 285 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GDD - Core Loop (Driftwrights)` connect `Overview & Monetization` to `Luau Architecture & Templates`, `Maid & Controller Template`, `Driftwrights GDD Hub`, `SQL vs NoSQL Reference`, `Anti-Griefing & Run Progression`, `Economy Currencies & Sinks`, `Memory & State Notes`, `Multi-Tier Progression`, `Bug & Error Logs`, `Faucets, Sinks & Risks`, `Meta Loop & Reputation`, `Gear Tiers`, `Moment-to-Moment Loop`, `NPC Vendors & Rewards`, `Live Ops Hooks`, `Task Backlog & Modules`, `Season Track & Monetization`, `Context Management Rules`, `Token Optimization`?**
  _High betweenness centrality (0.286) - this node is a cross-community bridge._
- **What connects `CrewController`, `EconomyManager`, `Maid Module` to the rest of the system?**
  _131 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Maid & Controller Template` be split into smaller, more focused modules?**
  _Cohesion score 0.06290471785383904 - nodes in this community are weakly interconnected._
- **Why does `Master Index` connect `Memory & State Notes` to `Luau Architecture & Templates`, `Task Backlog & Modules`, `Performance Budgets`, `Vault Rules (CLAUDE.md)`, `Link Checker Script`, `Overview & Monetization`, `Engineering Rules`, `Bug & Error Logs`, `Context Management Rules`, `Tech Stack & Data Schemas`, `Token Optimization`, `Firewall Security`, `Testing & Deployment`, `Error Handling Protocols`?**
  _High betweenness centrality (0.180) - this node is a cross-community bridge._
- **Should `Link Checker Script` be split into smaller, more focused modules?**
  _Cohesion score 0.1111111111111111 - nodes in this community are weakly interconnected._
- **Why does `External Documentation` connect `Memory & State Notes` to `Callouts Reference`, `Copilot Relay Skills`, `JSON Canvas Skill`, `Obsidian Bases Skill`?**
  _High betweenness centrality (0.143) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `The Squall` and `Wardens`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._