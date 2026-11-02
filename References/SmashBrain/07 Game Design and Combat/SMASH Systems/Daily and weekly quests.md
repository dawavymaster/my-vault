---
title: Daily and weekly quests
tags: [quests, economy, ui, progression]
date: 2026-10-11
---
# Daily and weekly quests

Installed in Studio on 2026-10-11 by Codex. The owner requested the game's existing UI style, easy rotating daily goals, longer weekly goals, and a Rare-or-higher Mega Pack for finishing all weeklies.

## Player experience

- Arrow at the middle of the left edge opens/closes the drawer with a 0.32-second Quart-out slide. Repeated clicks cancel the previous tween cleanly.
- DAILY / WEEKLY buttons switch the objective list. Weekly has five rows and scrolls. The green dot indicates an available reward or saved pack.
- Three daily quests rotate at 00:00 UTC. Five weekly quests rotate Monday at 00:00 UTC. Everyone receives the same period's goals; rejoining does not reroll them.
- Each completed daily awards 150 Credits (ultimate goal: 175). Weekly quests award 300 each (ultimate goal: 350).
- Completing all five weeklies enables COLLECT MEGA PACK. The pack is stored in inventory and survives resets. Open it from the drawer in the lobby.
- Completed but unclaimed Credit rewards and the completed weekly Mega Pack auto-collect at reset, including when returning after being offline. Partial progress expires.
- Mega Pack: Rare 70%, Legendary 23%, Mythical 7%. No Common or Uncommon outcomes. Uses released heroes only; existing duplicate policy refunds 150 Credits. Staff ownership follows the existing pack policy. Owner pack-luck overrides do not alter these fixed Mega odds.
- Uses the existing pack tear / hero-card reveal with a MEGA PACK opening label.

## Rotating objective pool

| Objective | Daily targets | Weekly targets |
|---|---|---|
| Vanquish heroes | 4 / 5 / 6 | 20 / 25 / 30 |
| Successful parries | 4 / 5 / 6 | 15 / 20 / 25 |
| Ultimate activations | 1 / 2 / 2 | 6 / 8 / 10 |
| Confirmed hits | 20 / 25 / 30 | 120 / 150 / 180 |
| Damage dealt | 450 / 600 / 750 | 3000 / 4000 / 5000 |

Daily chooses three distinct objective types on a deterministic rotating schedule; weekly uses all five with changing order and targets.

## Implementation

- `ReplicatedStorage.SpiderCombat.QuestConfig`: pure rotation, period calculation, progress, claims, rollover settlement, snapshot and Mega rarity rules.
- `ServerScriptService.QuestProgress`: server-only BindableEvent bridge. No client-reported progress.
- `ServerScriptService.QuestEconomy`: binds into UniverseRounds Economy; shares its profile lock, session lease and writer. Credit claims and pack consumption commit their flags/items in the same profile write.
- `UniverseRounds`: binds and starts QuestEconomy and flushes queued progress before the final leave save.
- `ReplicatedStorage.UniverseRound.Quests`: server-created RemoteEvent; accepts State, Claim, OpenMega only. Claims validate current period, completion and prior collection.
- `StarterPlayerScripts.QuestClient`: native responsive UI using Theme089/Oswald Bold, charcoal/gold panels, green claim states, purple Mega reward. At least 16px text after drawer scaling; compact landscape layout.
- `TextSize191`: skips ScreenGuis carrying ManagedQuestTypography so this drawer's own responsive typography is not inflated by the global sweep during initial camera setup.
- Progress hooks: SpiderCombat confirmed hits / deaths / successful parries; UltimateService101 successfully accepted, charge-consuming ultimates; DuelService158 damage / counters / knockout round wins; DuelSpecials165 supers and their damage. Duel counters count as parries. Generic timed blocks do not.
- Arena and training use the common combat hooks; duel/campaign use DuelService158. Lobby events, self-hits and NoKOReward089 targets do not count through the world-hit bridge. Free test ultimates do not advance ultimate goals.
- Saved field `Quests` lives in the existing `SmashUniverseProfiles_083` profile (`_Studio` in Studio), alongside Credits and Owned. Ordinary progress follows existing autosave; claims/opening use immediate durable writes.

## Design and verification

[Figma daily/weekly drawer and objective variants](https://www.figma.com/design/blDbLDPmg9K9ps3ry86QF2?node-id=26-11). Editable Oswald layers and local quest tokens, matching the existing Daily Shop 192 design.

Verified in Studio: script startup, profile-ready state, arrow open/close, daily/weekly switching, all five weekly rows and scrolling, no overflowing visible labels at desktop, simulated 375×812 portrait, and 844×390 landscape dimensions.

Pure-rule checks: daily/weekly rollover, Monday reset, completed reward settlement, stale and duplicate claim rejection, saved Mega inventory preservation; 10,000 Mega rolls were all Rare+ (7,039 Rare, 2,248 Legendary, 713 Mythical).

Transaction harness with isolated mock profile/writer: failed save leaves claims/balances/inventory unchanged; successful claims persist flags and rewards together; duplicate/reloaded claims do not write twice; pack consumption and hero grant commit together; empty inventory cannot open. It did not grant test rewards to the owner's real profile. Production cross-server persistence still needs the usual published-game smoke test.

Backups: ServerStorage.UltimateBackups, suffix `_preQuests_20261011` for UniverseRounds, SpiderCombat, UltimateService101, DuelService158, DuelSpecials165, DailyShop192, TextSize191. Local source copies and test harness: `C:/Users/hayks/OneDrive/Documents/ChatGPT/Roblox Studio/outputs/quests`.

Studio left in Edit. Not saved or published; owner handles both.

Related: [Game overview](INDEX.md), [UI style guide](../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md), [Daily shop and character packs](Daily%20shop%20and%20character%20packs.md), [Data and persistence](../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md)

