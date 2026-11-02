---
title: Shockwaves and rings
tags: [vfx, shockwave, ring, beam, particles]
date: 2026-10-25
---
# Shockwaves and rings

## Purpose
Build expanding rings (impact shockwave, ground ring, air-pressure ring) without meshes. The owner explicitly likes "expanding rings" with brief bright release and quick dissipation (2026-10-14).

## Mechanism (own words)
Four non-mesh constructions, each with a different spatial behaviour:
1. **Camera-facing ring sprite.** Cheapest and reads from any angle, but it's always a circle facing you, so it can't show orientation. Good for air bursts at the contact point.
2. **Ground-flat ring sprite.** A particle with `Orientation` VelocityPerpendicular lies perpendicular to its velocity. Emitting with a tiny upward speed makes the quad lie flat on the ground, so it can show an oriented ring on a surface. This is a widely used community trick; verify it in Studio.
3. **Beam ring.** Two Beams form two half-circles (cubic Bézier semicircle). It's a true 3D ring with thickness from `Width`. It can tilt to any plane (a vertical punch ring) and can be expanded by tweening attachment positions and CurveSize.
4. **Particle ring of dust.** A Disc shape with ShapeStyle Surface and ShapePartial 1 emits from the rim only; outward speed spreads a dusty ring. It's physical and soft.

Realtime VFX critique: the shockwave must expand very fast at first, then slow (hyperbolic), it must not outshine the core, and it should start on the true impact frame, not before.

## Roblox recipe
**Ground-flat ring (method 2):**
- ParticleEmitter on an attachment 0.1 studs above the ground, `EmissionDirection` Top (or attachment +Y up).
- `Emit(1)`, `Speed` 0.01, `SpreadAngle` (0, 0), `Orientation` VelocityPerpendicular, `Acceleration` 0, `Drag` 0.
- `Lifetime` 0.35, `Size` (0, 1) → (0.15, 9) → (0.4, 12) → (1, 13).
- `Transparency` (0, 0) → (0.25, 0.2) → (1, 1), `Texture` T_Ring, `LightEmission` 0.8, `ZOffset` 0.2.
- Add a second, darker ring (dust colour, LightEmission 0, Lifetime 0.5, Size to 15) to ground it.

**Beam semicircle math (method 3):**
- For radius r, put A0 and A1 at opposite ends of a diameter.
- A cubic Bézier approximates a semicircle when both handles are perpendicular to the diameter and about (4/3)·r long.
- Roblox puts P1 at CurveSize0 along A0's **+X** axis and P2 at CurveSize1 along A1's **−X** axis. So orient A0's +X toward the bulge, orient A1's +X away from it, and set CurveSize0 = CurveSize1 = 1.333·r.
- The second beam mirrors this for the other half.
- `Segments` 24 per half, `Width0` = `Width1` = 0.4-1.0, `FaceCamera` false, Texture T_RingBand with `TextureMode` Stretch, `TextureLength` 1, `LightEmission` 1.
- Expand: tween both attachments' positions outward from r=1 to r=10 over 0.25 s (Quint Out), set CurveSize = 1.333·r every frame (RenderStepped on the client), and tween Transparency via NumberSequence swaps or a Forge curve.

**Rim dust (method 4):** carrier part 1x0.2x1, `Shape` Disc, `ShapeStyle` Surface, `ShapePartial` 1, `ShapeInOut` Outward, `Emit(24)`, `Speed` 18-26, `Drag` 5, `Lifetime` 0.5-0.8, puff texture, `Size` 1.5 → 3.

## Failure checklist
- The ring expands linearly or starts before contact.
- A camera-facing ring used where the ring should lie on the ground (it tilts with the camera).
- Beam halves with mismatched widths or a visible seam (Z-fight). Use `ZOffset` to separate.
- Too few beam segments: a polygonal ring (use at least 20 per half).
- The ring brighter than the hit core.
- The ring lingers past 0.6 s on a gameplay hit.

## Sources
- Roblox Beams guide, local import (`.../Documents/effects/beams.md`): P0-P3 control-point rule with +X and −X axes. Beam reference: Segments default 10, n−1 rule, ZOffset against Z-fighting, TextureMode. Online: https://create.roblox.com/docs/effects/beams
- Roblox particle emitter guide: Disc ShapePartial = rim-only at 1; Orientation modes. Local import.
- [Realtime VFX lightning critique](https://realtimevfx.com/t/lightning-strike-stylized-what-do-you-guys-think-update/1972): read; hyperbolic shockwave, timing, competition with the core.
- The (4/3)·r semicircle handle is standard Bézier geometry, not from a Roblox source.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), VFX examples 2026-10-14.

## Evidence limits
The ground-flat VelocityPerpendicular trick and the beam axis orientation for the ring haven't been verified in Studio in this track. How a non-FaceCamera beam's ribbon faces relative to its attachments also needs a visual check.

## Next test
Build a static r=5 beam ring from two beams and screenshot it from the top and from 30° above to confirm it's circular and seamless. Then test the expansion.

Related: [Track index](INDEX.md) · [Beams](20%20Beams%20curves%20segments%20and%20scrolling.md) · [Heavy haymaker recipe](30%20Recipe%20heavy%20haymaker%20shockwave.md)
