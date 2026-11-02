---
title: Destruction
tags: [destruction, maps]
---
# Destruction

## For players
Walls, glass and props break under hits. Punches leave holes and blasts carve openings. The map resets after the match.

## Where
- `ServerScriptService.CityDestruction` (ModuleScript, server only).
- `ServerScriptService.CityDestructionBridge`: connects the bindables `ServerScriptService.DamageEnvironment` and `BlastEnvironment`, and turns any `Explosion` into `Blast(pos, radius, 200)`.
- `StarterPlayerScripts.SeismicFX088`: client-side ground breakup.

## How it works
- API: `Damage(part, amount, position)` and `Blast(position, radius, amount)`.
- Health is per tagged wall section or prop; glass breaks on its own. Foundations, floors, stairs, boundaries and moving traffic stay intact.
- Acts on the map named by the workspace attribute `ActiveMap` (default CrossroadsCity).
- Build 153: a unit with a `ChunkSize` attribute splits into bricks of that size on its first hit.
- Build 188: any damage sets `Dirty179` on the map so it is reset after the match.
- Counters reset when `MapGeneration` changes.

## Key tunables
- FINE_LIMIT 9000 bricks alive at once (past that, panels break whole).
- FINE_PER_PART 320.
- Ultimates: DestructionRadius 20, DestructionDamage 145.

Related: [Match flow](Match%20flow.md), [Ultimates and cutscenes system](../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [Game overview](INDEX.md)
