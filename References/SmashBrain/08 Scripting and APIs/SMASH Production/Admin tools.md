---
title: Admin tools
tags: [admin, qa]
---
# Admin tools

## For players
Only the game's owner sees the admin panel (F8).

## Where
- `ServerScriptService.Admin134`: server authority.
- `StarterPlayerScripts.AdminClient134`: the panel. Everyone receives announcements.
- `StarterPlayerScripts.AdminSpawnUI155`: adds NPC spawning to the panel.
- `ServerScriptService.AdminNPC155` and `NPCSpawn155`.
- Remote: `ReplicatedStorage.OwnerAdmin134.Command` (RemoteEvent).
- QA:
  - `ServerStorage.QAUlt188` runs any cutscene director headless in Edit mode and reports errors.
  - ZZPrimeUltTest184 and ZZUltTest188 (StarterPlayerScripts) are temporary Studio-only test drivers.
  - ServerProbe147 and MemoryProbe145 are diagnostics for the live-only freeze.

## How it works
- Owner check: creator is a User and `UserId == CreatorId`. The GUI and attributes confer no permissions. The server sets the player attribute `OwnerAdmin134` to show the panel.
- Actions:
  - `Credits`: grant through Economy.
  - `God`, `Freeze`.
  - `Control`, `ControlInput`, `Release`: take over another player.
  - `Announce`: limited to one every 4s.
  - `State`.
  - `SpawnZombies155`, `SpawnHero155`, `ClearNPC155`.
- Every other action is limited to one per 0.4s.
- Attributes set: `AdminFrozen134`, `AdminControlledBy134`, `AdminControlling134`, `AdminControlTarget134`.

## Workflow rules
- Back up to `ServerStorage.UltimateBackups/<Name>_preNNN` before editing.
- Edit mode only.
- Never save or publish for the owner.

Related: [Ultimates and cutscenes system](../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [Zombies survival](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Zombies%20survival.md), [Code map](Code%20map.md), [Game overview](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md)

## Pack luck (192, 2026-10-11)
- Admin panel (F8) has a PACK LUCK slider (1x-10x, steps of 0.5) for the selected player; it saves on release (`Admin134` action `Luck`).
- Stored as the server-only player attribute `PackLuck192` (not saved between sessions; resets to 1x on rejoin). Clients can't set it.
- `Shop192.Roll(rng, luck)` multiplies each rarer tier's weight by luck^tier: at 10x Mythical is ~72%, Legendary ~19%.
- Backups: Admin134_pre192, AdminClient134_pre192.
