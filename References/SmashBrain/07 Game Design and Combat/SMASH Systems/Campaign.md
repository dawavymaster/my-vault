---
title: Campaign
tags: [campaign, story]
---
# Campaign

## For players
Story mode played on the duel engine. DC chapter one ("SIGNALS OF APOKOLIPS") is playable. Players level campaign heroes and spend points on HP and damage ranks.

## Where
- `ServerScriptService.CampaignService162`: orchestration. Clients choose intent; only duel outcomes award XP.
- `ServerScriptService.CampaignProgress162`: persistence.
- `ServerScriptService.CampaignStage162`: five story arenas.
- `StarterPlayerScripts.CampaignClient162`.
- `ReplicatedStorage.SpiderCombat`: CampaignCatalog162, CampaignScenes162, CampaignExpansion163, CampaignWorld163, CampaignStyle173.
- Remote: `Campaign162` (RemoteEvent).

## How it works
- Saved in DataStore `SmashCampaign162` (`_Studio` suffix in Studio).
- Each record holds: `schema`, `catalogVersion` (2), `revision`, `selected` (default Batman), `completed`, and `receipts` (a ledger of match results).
- `heroes[id]` holds `level`, `xp`, `points`, `hpRank`, `damageRank` and `unlocked`.
- Invalid records are rejected and never replaced with a blank save.
- A hero must belong to the level's world. In Studio, and for the owner (179), every hero and battle is open; this is a session overlay that is never saved.

## Key tunables (CampaignCatalog162)
MAX_LEVEL 20, MAX_RANK 10, HP_PER_RANK 0.05, DAMAGE_PER_RANK 0.04. XP for the next level = 100 + 25 x (level - 1).

## Known issues and history
- 2026-10-03 (Update 165): actors face each other.
- 167: added levels are flagged `added167`.

Related: [Duels](Duels.md), [Data and persistence](../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md), [Game overview](INDEX.md)
