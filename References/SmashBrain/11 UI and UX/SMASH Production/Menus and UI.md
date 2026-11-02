---
title: Menus and UI
tags: [ui, menu]
---
# Menus and UI

## For players
Main menu with six numbered tabs:
1. PLAY
2. HEROES
3. SHOP
4. COLLECTION
5. PROFILE
6. SETTINGS

## Where
- `StarterPlayerScripts.UniverseMenu` (LocalScript, 698 lines): roster, saved collection, matchmaking and spectating.
- `ReplicatedStorage.SpiderCombat`: Theme089 (hex buttons and colours), PlayModes172 (mode picker inside PLAY), CombatStyle172 (combat HUD art), CampaignStyle173 (Campaign and Clash presentation), ComicSpeech118.
- `ReplicatedStorage.UniverseRound.Previews`: inert hero and skin models used by the roster and shop viewports (built by UniverseRounds).

## How it works
- Internal page ids are Play, Roster (HEROES), Shop, Inventory (COLLECTION), Stats (PROFILE) and Settings.
- The menu talks to the server through `UniverseRound.Request` (queue, vote, hero, test spawn) and `UniverseRound.Economy` (shop state, purchase, equip).
- Test arena: PLAY, then pick a map, then Spawn Now (`Request` action `TestSpawn`, which sets `TestPlaying`).
- SETTINGS holds visual options that apply immediately, plus a CONTROLS reference.
- The player attribute `HeroMenuOpen` blocks ultimates and RMB camera look.

Related: [Loading screen](Loading%20screen.md), [Economy shop and skins](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Economy%20shop%20and%20skins.md), [Match flow](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md), [Game overview](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md)

## Hold-TAB scoreboard — 2026-10-11
- Owner requested existing Figma UI, vanquishes, assists, humans and replaceable bots; portraits must be the **head only of the current character**.
- [The Lineup in Figma](https://www.figma.com/design/blDbLDPmg9K9ps3ry86QF2/SmashUniverse-Hero-Cards-191?node-id=42-56), reusable Fighter 42:65. Existing charcoal/gold tokens, Oswald Bold, editable rows, real game artwork.
- Installed StarterPlayerScripts.ScoreboardClient, ServerScriptService.ScoreboardService and ScoreboardBootstrap. TAB is held, not toggled; release, cancellation, text focus and window-focus loss close it. Default Roblox player list disabled. Fade/slide 0.16/0.12s; respects ScreenGui safe-area size; scrolling rows on short windows. TextSize191 respects ManagedScoreboardTypography.
- Every connected human and authoritative ArenaBotService roster entry is listed, including dead/pending bots. Sort: vanquishes, assists, username. YOU highlight, explicit AI badge, hero/status subtitle. Server-only snapshots; clients cannot increment stats. Existing human RoundKOs and bot counters retained. Assists reset each round and on human round entry.
- Assists: shared SpiderCombat.Hit positive damage; at least 10 damage within 12 seconds, contributor still active, killer excluded, once per victim life. Retired bots and unrelated NPCs excluded. Deferred settlement includes killing hit. No assist currency rewards added.
- Portraits copy only the actual dressed Head and head-connected hair/helmet/mask parts, replicated under RoundScoreboard.Heads. Works outside client streaming range, retains actual heads through death, uses existing dressed Previews before first spawn if available. Character/hero/skin changes rebuild portraits. Closed UI destroys viewport clones.
- Verified two Play sessions: real TAB open/release, typing suppression, default list disabled, six roster/head entries, safe-area containment, zero viewport clones while closed. Native Combat.Hit assist award, killer exclusion, subthreshold exclusion, duplicate death and retirement exclusion passed. Controlled population 5→4→5 passed. Actual bot death retained row/head and respawned with the same identity. Real multi-client joins and every hero/skin crop need broader playtests.
- Backups in UltimateBackups: ArenaBotService_preScoreboard_20261011, SpiderCombat_preScoreboard_20261011, TextSize191_preScoreboard_20261011. Sources/reports in ChatGPT/Roblox Studio/outputs/scoreboard. Returned to Edit; no save/publish.

## Slanted health and ultimate fills — 2026-10-11
- Owner requested fills follow the gold parallelogram outline, darken toward the bottom, and show damage as a red segment sliding down to the new health.
- Updated existing Figma HUD 191 (2:2): health 2:4, ultimate 2:6, recent-damage layer 44:98. Preserved measured slope 0.21; green/gold top-to-bottom shading and red damage-trail study.
- CombatStyle172 replaced competing UIGradients with bounded horizontal raster spans (up to one pixel tall at normal HUD sizes, 128 maximum per layer). Both edges retain the chrome slope even at low percentages; filled area is proportional to the value. No newly uploaded textures required.
- UltimateClient101 now uses the same 11px horizontal/9px vertical inset as health (width minus22, height minus18), fixing the short charge fill.
- SpiderClient delegates health transitions to CombatStyle172.UpdateHealth: green settles in 0.10s, red recent damage holds 0.16s then slides for 0.48s. Cancels obsolete tweens on rapid hits; healing uses 0.20s; respawn/MaxHealth changes reset immediately.
- Tested live full bars, 10% charge and actual 75HP test damage. Seven transition cases passed: initial, damage trail, rapid hits, healing, MaxHealth reset, respawn and zero. Ten geometry cases passed at 386/220px and 0/1/10/50/100%; initial test assumption was corrected to use Roblox actual pixel-rounded width.
- Backups: CombatStyle172_preSlantedMeters_20261011, SpiderClient_preSlantedMeters_20261011, UltimateClient101_preSlantedMeters_20261011 under UltimateBackups. Source/report: outputs/slanted-meters. Returned to Edit; no save/publish.
