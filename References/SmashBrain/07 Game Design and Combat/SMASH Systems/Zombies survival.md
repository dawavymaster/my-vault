---
title: Zombies survival
tags: [zombies, mode]
---
# Zombies survival

## For players
Co-op wave survival for up to 4 players, 100 waves, ending with the boss Patient Zero.

## Where
- `ServerScriptService.Survival153` (mode), `ServerScriptService.SurvivalConfig153` (difficulty tables).
- `ServerScriptService.ZombieBoss156`, `ServerScriptService.ZombieLooks156`.
- `StarterPlayerScripts.SurvivalClient153`, `StarterPlayerScripts.SurvivalLocators155`.
- `ReplicatedStorage.SpiderCombat.ZombieMotion156`.
- Started by UniverseRounds when mode is Zombies. The round limit is 21600s.

## How it works
- `Config.Plan(mode, wave, players)` returns the zombie count, max alive, health and damage scaling, and the reward.
- Count = min(64, 4 + wave/2 + 2 x players).
- Reward per cleared wave = 20 + 2 x wave, plus 60 every 10th wave.
- Locators for the last five zombies count the alive ones plus those still to spawn.
- Admin-spawned zombies give no reward.

## Key tunables (SurvivalConfig153)
MaxWaves 100, MaxSquad 4, Intermission 8s.

Zombie types:

| Type | Display name | HP | Speed | Damage |
|---|---|---|---|---|
| Walker | Shambler | 20 | 12 | 3 |
| Runner | Runner | 16 | 23 | 2 |
| Armored | Armored | 60 | 10 | 4 |
| Spitter | Spitter | 26 | 11 | 4 |
| Exploder | Volatile | 24 | 16 | 9 |
| Brute | Brute | 100 | 9 | 6 |
| Boss | Plague Colossus | 260 | 12 | 8 |
| FinalBoss | Patient Zero | 1100 | 13 | 10 |

## Known issues and history
- 153: mode added.
- 156: looks, procedural animation and the final boss (Update 158 installer).

Related: [Match flow](Match%20flow.md), [Admin tools](../../08%20Scripting%20and%20APIs/SMASH%20Production/Admin%20tools.md), [Game overview](INDEX.md)
