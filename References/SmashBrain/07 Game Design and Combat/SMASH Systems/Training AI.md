---
title: Training AI
tags: [ai, bots]
date: 2026-10-11
---
# Training AI

## For players
A training dummy bot near the north spawn of the city map. It has three modes and pays 100 Credits per knockout.

## Where
- `ServerScriptService.CityTrainingAI` (89 lines). Bots spawn in `workspace.TrainingArena`.
- `ServerScriptService.BotProfiles155`: tactical ranges per ability for bots.
- `ServerScriptService.AdminNPC155` and `NPCSpawn155`: owner-spawned NPCs.

## How it works
- Rebuilt on each map generation. The bot is a clone of StarterCharacter named "Training AI" with 250 HP, tagged `CityTrainingAI`, Hero `TrainingBot`.
- 192 (2026-10-10): dressed for the tutorial with the Civilian NPC look (shirt, pants, face, JE Hair, skin colours) copied from `ServerStorage.CinematicImported107.Civilian NPC.Dummy`. Backup: CityTrainingAI_pre192.
- Placed at the first clear floor spot next to `Spawns.NorthSpawn`.
- Modes: PASSIVE, SPARRING, GUARD.
- UniverseRounds pays the reward if the killer hit it within the last 30s. The attribute `TrainingRewardPaid097` prevents paying twice; `NoKOReward089` disables the reward.

## Key tunables
Bot HP 250, reward 100, hit window 30s.

## Autonomous arena opponents (2026-10-11)

[Arena AI](Arena%20AI.md) is a separate system: six total human/bot slots, five opponents for one connected human, independent bot-versus-bot fights and ordinary match/quest integration. It does not replace the training dummy or owner-spawned AdminNPC155. The shared CityTrainingAI tag supplies existing animations/VFX.

Related: [Match flow](Match%20flow.md), [Admin tools](../../08%20Scripting%20and%20APIs/SMASH%20Production/Admin%20tools.md), [Game overview](INDEX.md)

## Removal on two maps — 2026-10-11
- Owner requested no training dummy in Metropolis or Kahndaq. CityTrainingAI.boot clears the previous TrainingArena and returns for CrossroadsCity/EgyptianVillage; rejects stale map-generation boot jobs. Other maps and arena filler bots remain enabled.
- Verified TrainingArena absent in Metropolis Waiting and queued Kahndaq Round, with five autonomous bots present. Backup CityTrainingAI_preTerrainDummyFix_20261011.
