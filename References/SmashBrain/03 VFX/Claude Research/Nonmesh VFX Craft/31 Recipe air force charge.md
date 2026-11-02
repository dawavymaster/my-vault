---
title: "Recipe: air / force charge (no fire)"
tags: [vfx, recipe, charge, air, force, non-mesh]
date: 2026-10-25
---
# Recipe: air / force charge (no fire)

## Purpose
A charge-up for force- or air-based heroes (Superman's wind-up, a telekinetic push, Aang-style air): pressure gathering toward the hand or chest, with no flame language, then a directional release.

## Mechanism (own words)
Air is invisible, so it's shown through what it moves and distorts: dust drawn inward, thin curling wisps, pressure rings, and a compressed bright focus. The AoE guide suggests anticipation where energy pulls inward like a countdown, or a faint flicker that brightens as the cast completes. Calm charges pulse slower than the heartbeat (VFX Apprentice). The read is "power gathering here, about to go that way". The fighter's face and hands must stay visible (vault charge recipe).

## Roblox recipe
Focus attachment at VFX_RFist or VFX_Chest. Charge phase c runs 0 → 1 over the move's approved charge time (example 1.2 s).

| # | Layer | Settings | Timing |
|---|---|---|---|
| 1 | Inward wisps | carrier Sphere part radius 4 around the focus, Shape Sphere, Surface, ShapeInOut Inward; texture: thin curved white wisp; Orientation VelocityParallel; Speed 10; Lifetime 0.36 (≈0.9·r/v); Size 0.3-0.6; Squash 1.5; Transparency (0, 1) → (0.3, 0.4) → (1, 1); LightEmission 0.5; Color white tinted pale blue | Rate 18 → 45 as c rises |
| 2 | Drawn-in ground dust | Disc carrier radius 5 at the feet, ShapePartial 1, ShapeInOut Inward, Speed 6-9, puff texture, Size 1.5, LightEmission 0, LightInfluence 1, Lifetime 0.6 | Rate 6 → 14 |
| 3 | Pressure rings collapsing | T_Ring on the focus, FacingCamera, Size (0, 6) → (1, 0.5) (shrinking = inward), Transparency (0, 1) → (0.3, 0.5) → (1, 1), Lifetime 0.4, LightEmission 0.6 | Emit(1) every 0.45 s early → every 0.25 s late (under 1 Hz early, faster at the end) |
| 4 | Focus core | LockedToPart true, T_Core soft, Size 0.6 → 1.8 scaled with c, Lifetime 0.25 overlapping, Brightness 1 → 3, LightEmission 1 | Rate 10 |
| 5 | Orbit ribbons (optional) | 2 Beams around the forearm, CurveSize 1.2, Width 0.15 → 0.02, TextureSpeed 3, attachments rotated at 240°/s | full charge only (c > 0.6) |
| 6 | Release burst | at release: core Emit(1) Size 4; outward streaks VelocityParallel Speed 60, SpreadAngle (12, 12) along the attack; ring VelocityPerpendicular along the attack axis, Size 2 → 12 in 0.25 s | release t=0 |
| 7 | Cleanup | Clear layers 1-5 at release (source-phase layers); layer 6 dissipates in the world | release |

Colour language: white, pale blue and grey. **No orange, no flame flipbooks, no upward-licking shapes.**

## Failure checklist
- Wisps crossing through the centre and out the other side (lifetime too long).
- Inward layers still gathering after release.
- An orange or flame-shaped look (wrong element).
- The aura covering the face or hands.
- Ring pulses faster than about 1 Hz early in the charge (reads frantic).
- Ground dust drawn in on a mid-air charge (needs a floor check).

## Sources
- [VFX Apprentice AoE guide](https://www.vfxapprentice.com/blog/area-of-effect-aoe-in-games): inward-pull anticipation.
- [VFX Apprentice timing](https://www.vfxapprentice.com/blog/the-soul-of-effects-what-is-timing-in-vfx): heartbeat pacing.
- Roblox particle guide (Sphere Inward needs a BasePart parent), local import.
- Vault: [A charge aura that preserves the fighter](../../Non-mesh%20Production/Design%20Recipes/02%20A%20charge%20aura%20that%20preserves%20the%20fighter.md); [Projectile wakes and air-pressure intervals](../../Non-mesh%20Production/Expansion%2002/Design%20Recipes/03%20Projectile%20wakes%20and%20air-pressure%20intervals.md).

## Evidence limits
An untested original recipe. Charge durations must come from the move's approved data; this note doesn't change gameplay timing.

## Next test
Record the charge at c = 0.2, 0.6 and 1.0 plus the release from the player camera. Check that wisps never cross the centre and the face stays clear.

Related: [Track index](INDEX.md) · [Emission shapes](16%20Emission%20shapes%20and%20spatial%20distribution.md) · [Aura recipe](35%20Recipe%20aura%20without%20outline.md)
