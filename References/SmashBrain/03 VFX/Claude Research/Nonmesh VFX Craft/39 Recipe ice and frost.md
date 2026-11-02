---
title: "Recipe: ice and frost"
tags: [vfx, recipe, ice, frost, non-mesh]
date: 2026-10-25
---
# Recipe: ice and frost

## Purpose
Ice blasts, frost breath and frozen-ground effects with crystalline readability, made only from particles, beams and flipbooks (no ice meshes; solid ice set pieces would be props, and need an owner decision).

## Mechanism (own words)
- Frost leans blue (Riot convention).
- Ice's shape language is angular and crystalline, the opposite of soft fire: sharp shards, hexagonal sparkle, straight cracks.
- Its motion is **slow-in, sudden set**: mist drifts and gathers, then crystals snap into place in a few frames and hold briefly.
- The vault's 2026-10-16 ice study observed gathering filaments separated from solid aftermath, and the water/frost recipe describes frost deposition.
- The frozen aftermath must clear quickly in gameplay (owner: no lingering residue).
- Cold mist is normal-blend, low-value white-blue (not additive glow). Sparkles are tiny additive glints.

## Roblox recipe: ice blast hitting a target and the ground
Colour set: mist 200,225,240; ice body 150,210,255; edge highlight white; deep shadow 60,110,170 (never pure black).

| # | Layer | Settings | Timing |
|---|---|---|---|
| 1 | Cold gather (anticipation) | hand socket, Sphere r 1.5 Inward, thin white wisps, Speed 5, Lifetime 0.28, LightEmission 0.3 | −0.25 → 0 |
| 2 | Frost breath or stream | cone from the hand: Box carrier at the hand, EmissionDirection Front, SpreadAngle (12, 12), Speed 25-35, Drag 3, mist puff flipbook (BlendFrames), Size 0.8 → 3.5, Transparency (0, 0.5) → (1, 1), Lifetime 0.5-0.7, LightEmission 0, LightInfluence 0.5 | 0 → 0.4 |
| 3 | Shard spray (primary) | T_Shard Grid2x2 StartRandom Framerate 0, Orientation VelocityParallel, Squash 0.8, Speed 30-45, SpreadAngle (10, 10), Drag 4, Size 0.4-0.7, Lifetime 0.35, LightEmission 0.4, LightInfluence 0.3, Color ice body | Emit(14) at 0 |
| 4 | Impact crystal snap | at the hit: crystal-burst flipbook (4x4 OneShot, shards growing outward in 3-4 frames, then holding), Size 4.5, Lifetime 0.45, LightEmission 0.5, Brightness 2; plus a hex sparkle Emit(10) (tiny 6-point glints, Size 0.15-0.3, Lifetime 0.3-0.5, LightEmission 1, Brightness 4) | 0.00 |
| 5 | Frost ground spread | flat frost-crack texture via VelocityPerpendicular along the normal, Size (0, 1) → (0.2, 8) → (1, 8.5), Transparency (0, 0.1) → (0.7, 0.3) → (1, 1), Lifetime 0.9, LightEmission 0, LightInfluence 1 | 0.02 |
| 6 | Frozen mist settle | Disc rim around the impact, Speed 3-5, Drag 2, Acceleration (0, −0.5, 0) (cold air sinks), Size 2 → 4, Lifetime 1.0, Transparency 0.7 → 1 | Emit(10) at 0.05 |
| 7 | Shatter exit | at 0.6 s: shard fragments Emit(10) Speed 8-14, Acceleration (0, −40, 0), Lifetime 0.4; crystal and ground layers end | 0.6 → 1.0 |
| 8 | Light | PointLight cool blue Range 10, Brightness 1.5 → 0 over 0.3 s | 0.00 |

Total about 60 particles; everything gone by 1.0 s in gameplay. Cinematic versions can hold the frozen state longer.

## Failure checklist
- Soft round blobs for ice (wrong shape language).
- Additive mist glowing like magic smoke.
- Crystals fading in slowly instead of snapping.
- Frost residue staying on the ground for seconds.
- Mist rising like steam (cold air sinks: negative Y acceleration).
- Pure white everything with no blue value structure.

## Sources
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): frost-blue convention, shape and value rules.
- Roblox ParticleEmitter reference and particle guide (flipbook OneShot, VelocityPerpendicular, Acceleration), local imports.
- Vault: [Ice moveset separates gathering filaments from solid aftermath](../../Non-mesh%20Production/Expansion%2002/Visual%20Studies/01%20Ice%20moveset%20separates%20gathering%20filaments%20from%20solid%20aftermath.md); [Water momentum and frost deposition](../../Non-mesh%20Production/Expansion%2002/Design%20Recipes/01%20Water%20momentum%20and%20frost%20deposition.md); [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
An untested original recipe. No ice-specific AAA source was fetched in this track (search budget exhausted). Rely on the vault's ice visual study for actual reference frames.

## Next test
Record the blast hitting a dummy and the floor from the caster camera and a side view. Check the crystal snaps within 4 frames and everything clears by 1.0 s.

Related: [Track index](INDEX.md) · [Flipbook authoring](07%20Flipbook%20authoring%20for%20Roblox.md) · [Erosion and dissolve](08%20Erosion%20and%20dissolve%20without%20shaders.md)
