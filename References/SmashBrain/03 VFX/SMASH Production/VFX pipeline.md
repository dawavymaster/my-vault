---
title: VFX pipeline
tags: [vfx]
---
# VFX pipeline

## For players
All hit flashes, ability effects, trails and impacts. Client-only, never affects gameplay.

## Where (all `ReplicatedStorage.SpiderCombat` unless noted)
- FX135: primitive library `F` (parts, bursts, lights, props). Effects expire through its own queue (139).
- Cues135A..O: per-hero move cues composed from `F` (tables `Cues`, `Watch`, `M1`, `Hit`, `Victim`, `Init`).
- VFX181: textured preset layer for every hero, played through `ReplicatedStorage.EmitModule` (VFX Forge runtime); hooks every damaging "Hit" and CombatPose change. Client player is VFXClient181.
- VFXTextures165, VFXTextures181: texture tables.
- DuelVFX165 and `ReplicatedStorage.VFXLibrary165`: duel templates.
- Per-hero cutscene FX modules (`<Hero>FX<NNN>`).

## How it works
Server sends compact cues; clients compose effects in time with the pose. Phasing: anticipation, impact, follow-through, fade.

## Rules (VFX_BRIEF_166)
- Respect `F.low()`.
- `F.light` brightness at most 3.
- No saber trails, gore or brands.
- Projectiles must be physical objects.
- Keep modules under 195,000 chars and functions under 200 locals.
- Owner taste: geometry-built, physical effects, no flat picture sprites.
- No text in textures that risks moderation.

## Known issues and history
- 166: VFX upgrade.
- 167: prop meshes.
- 181: textured layer.
- 2026-10-10: speedster trail `dressSpeed189` added to Cues.
- Never `require` FX135 or Cues from MCP execute_luau: they wait on GameClock150 and the call times out.
- 2026-10-10: `DashFX191` (Q dash effects, see [Q dash](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Q%20dash.md)). Lesson: a local helper used before its `local function` line is nil at call time (the jet effect silently failed until moved below `emitFor`).

Related: [Hero looks and costumes](../../05%20Models%20and%20Materials/SMASH%20Production/Hero%20looks%20and%20costumes.md), [Ultimates and cutscenes system](../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [Duels](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Duels.md), [Game overview](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md)


## Confirmed damage flash — 2026-10-11 (198)
- HitFeedback198 LocalScript watches world Humanoids for actual health loss on Hero rigs. Other fighters briefly flash red (fill #FF342D, 0.72 transparency, no outline, 60ms hold + 180ms fade). Local character/lobby excluded; 250-stud camera range and Occluded depth avoid through-wall highlighting. Includes arena bots and duel actors without changing their materials or ability auras.
- One Highlight per damaged rig, refreshed by rapid hits, destroyed on fade/removal. Health increases and simultaneous max-health changes do not flash. Uses native Roblox Highlight; no new mesh/texture assets needed.
- Native arena test: three 4.5-damage hits, 25 visible flash frames, one Highlight maximum, removed afterward. Healing, max-HP change and ForceField-immune hit produced zero new flashes/markers. Test rigs/session removed. Broader device/multiplayer visibility remains to be assessed.

- Final 198 regression: Roblox emitted two HealthChanged callbacks during a MaxHealth clamp. Filter requires health below current maximum and rechecks after 50ms; final replicated clamp/heal test produced zero flashes, subsequent real damage produced one, and fade cleanup passed.

## Research and compatibility update — 2026-10-14

The [VFX deep dive](../Production%20Guides/VFX%20deep%20dive.md) covers native non-mesh effects as well as geometry. Read-only inspection confirms VFX181 already uses ParticleEmitters with Forge attributes. The live EmitModule exposes init/deinit/emit and Finished, while the inspected current upstream API includes additional helpers absent from the game. Native Trail retirement needs explicit ownership; do not assume generic Forge disable clears it. These are source findings, not a runtime upgrade or gameplay test.
