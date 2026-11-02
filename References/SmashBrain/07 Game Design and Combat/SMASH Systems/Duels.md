---
title: Duels
tags: [duel, pvp]
---
# Duels

## For players
Side-view 2D duel ("Injustice mode") against players or bots, with Super Moves and Clashes. Players can challenge friends.

## Where
- Server (`ServerScriptService`):
  - DuelService158: the match.
  - DuelMoves170: the 2D move engine.
  - DuelBoot170: switches the duel onto DuelMoves170.
  - DuelSpecials165: Super Move and Clash.
  - DuelStage158: arena.
  - DuelChallenges163: invitations.
- Client (`StarterPlayerScripts`): DuelClient158, DuelFX170, DuelFriends163.
- `ReplicatedStorage.SpiderCombat`: DuelCatalog158, Duel170Core, Duel170Kit, Duel170H01..H20 and Duel170H_<Hero>, DuelVFX165, DuelAtmosphere165, DuelHype165.
- `ReplicatedStorage.VFXLibrary165` and `ReplicatedStorage.ProjectileProps166`.
- Remotes: `Duel158` and `DuelChallenges163` (RemoteEvents).

## How it works
- Fully server-authoritative. Arena abilities never run in a duel.
- Moves are timelines of 2D actions (strike, move, shot, beam, zone, grab, warp, buff, counter).
- The player attribute `Duel158` blocks arena ultimates.
- Invitations grant no authority; both fighters are rechecked when the invite is accepted.
- Meter runs 0 to 100, which is four bars of 25. A Super Move costs 4 bars. A Clash lets each side wager 0 to 3 bars; only wagers are accepted during the cinematic.

## Key tunables (DuelSpecials165)
BAR 25, SUPER_TIME 3.1, CLASH_TIME 3.4, WAGER_TIME 1.75.

## Known issues and history
- 2026-10-03 (Update 165): story actors face each other, VFX templates, atmosphere, specials.
- Update 167: physical projectile props.
- 170: new 2D move engine.
- `Lighting.Technology` must be Future for sharp shadows; scripts cannot set it.

Related: [Campaign](Campaign.md), [VFX pipeline](../../03%20VFX/SMASH%20Production/VFX%20pipeline.md), [Remotes and events](../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md), [Game overview](INDEX.md)


## Ability damage reduction — 2026-10-11 (197)
- Ability damage reduced by 10% after normal scaling/rounding. Applies to DuelService158 ability hits/counters, DuelMoves170 damage-over-time and DuelSpecials165 Super hits. Light/heavy basic attacks retain their previous damage via an explicit basicAttack197 flag. Clash wager damage/healing remains the wager mechanic.
- Native Internals170 isolated tests passed: 100 base basic damage stays 100, 100 ability becomes 90, blocked 100 ability becomes 14.4, 80 counter becomes 72. Arena combat separately passes the same distinction, including melee specials and ranged basic attacks.
- Backups in UltimateBackups with suffix _preSmoothBalance197_20261011. Broader hero-by-hero end-to-end checks remain pending; no save/publish.
