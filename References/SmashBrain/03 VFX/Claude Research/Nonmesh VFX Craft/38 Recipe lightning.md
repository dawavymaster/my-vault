---
title: "Recipe: lightning"
tags: [vfx, recipe, lightning, thor, beam, non-mesh]
date: 2026-10-25
---
# Recipe: lightning

## Purpose
Lightning strikes and arcs (Thor, Storm, speedster crackle) that read as fast, bright and anchored, without random per-frame jitter.

## Mechanism (own words)
Professional critique of a stylized lightning strike (realtimevfx):
- lightning stays fixed once it anchors, so **don't scroll the texture along the bolt**;
- swap the bolt shape once or twice at the start to suggest flicker;
- a **blank frame** inside the strike adds punch;
- make the bolt thick and bright with a big flash;
- delay the ground shockwave about 0.1-0.15 s so it doesn't fire before the strike;
- keep the shockwave from outshining the bolt;
- the whole effect should take about 0.75 s, not 1.9 s.

Community Roblox modules build bolts from many short segments with layered Perlin noise and Bézier paths, client-side only, with a part cache. One thread advises limiting to about 6-7 bolts per profile for performance. The vault's 2026-10-16 recipe stresses stable main connections with brief branches.

## Roblox recipe: anchored strike (sky to ground, or hand to target)
Build the bolt as a chain of N straight Beams between N+1 attachments:
- N = 8-12 for a 30-stud bolt;
- zig-zag offsets perpendicular to the path, ±(0.08-0.15)·segment length, largest in the middle, zero at the ends;
- `CurveSize` 0, `FaceCamera` true, `Segments` 1 each;
- `Width0` and `Width1` 0.6 at the source tapering to 0.3;
- texture: hard white core with a soft edge (no scroll, `TextureSpeed` 0);
- `LightEmission` 1, `LightInfluence` 0, `Brightness` 5, Color white core with a hero-hue edge (Thor 150,200,255; Storm 220,230,255).
- Add a duplicate chain with Width ×3 and Transparency 0.6 as the glow shell.

| t (s) | Event |
|---|---|
| −0.12 | Pre-flash: target ground glow (flat soft disc, Size 3 → 5) and 3 tiny leader sparks from the source |
| 0.00 | Bolt shape A visible, full brightness; PointLight at the impact Range 24, Brightness 5 |
| 0.033 | **Blank frame**: all bolt beams disabled |
| 0.050 | Bolt shape B (new offsets) visible |
| 0.10 | Shape B stays; 2-3 branches (short 3-4 segment chains off mid-points, Width 0.15) appear for 0.05 s each |
| 0.12 | Impact core flash + flat ground ring (Size 2 → 12, Lifetime 0.3) + sparks VelocityParallel Speed 40, SpreadAngle (60, 60), Emit(12) |
| 0.22 | Bolt Width → 0 over 0.06 s; shell fades over 0.1 s |
| 0.30-0.75 | Residual crackle: 2 tiny arcs on the ground, scorch flash, light smoke Emit(6); all gone by 0.75 |

**Sustained arc (hand-to-target crackle):** regenerate offsets every 0.06-0.08 s (12-16 Hz), not every frame. Keep the endpoints fixed, so the main path stays stable and only offsets jump. Add a branch every 3rd regeneration.

**Pooling:** keep a pool of attachment-plus-beam segments per client (about 40). Never create Instances per regeneration.

## Failure checklist
- Texture scrolling along an anchored bolt.
- Offsets regenerated every frame (incoherent jitter).
- Shockwave before the bolt, or brighter than it.
- Bolt too thin or dim compared with the impact.
- Branches lingering as long as the main bolt.
- Effect lasting over 1 s.
- More than about 6-7 simultaneous bolts per client on mobile.

## Sources
- [Realtime VFX: stylized lightning strike critique](https://realtimevfx.com/t/lightning-strike-stylized-what-do-you-guys-think-update/1972): read (community).
- [DevForum: Lightning Beams v1.1 (Quasiduck)](https://devforum.roblox.com/t/843534): read (community); Lightning Module thread performance tip (search-result summary).
- Roblox Beam reference (FaceCamera, Segments, Width, TextureSpeed), local import.
- Vault: [Lightning with stable connections and brief branches](../../Non-mesh%20Production/Design%20Recipes/04%20Lightning%20with%20stable%20connections%20and%20brief%20branches.md); [Lightning flipbook authoring](../../Non-mesh%20Production/Expansion%2002/Visual%20Studies/03%20Lightning%20flipbook%20authoring%20from%20path%20to%20engine%20preview.md); [Thor](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Thor.md).

## Evidence limits
An untested original recipe. The blank-frame trick is community advice; check it doesn't read as a glitch at 30 fps clients.

## Next test
Strike a dummy at 60 fps and 30 fps captures, with and without the blank frame. Pick the version a reviewer calls punchier.

Related: [Track index](INDEX.md) · [Beams](20%20Beams%20curves%20segments%20and%20scrolling.md) · [Speed dash trail recipe](34%20Recipe%20speed%20dash%20trail.md)
