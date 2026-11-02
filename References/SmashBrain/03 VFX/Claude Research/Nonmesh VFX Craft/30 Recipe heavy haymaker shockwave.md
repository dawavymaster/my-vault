---
title: "Recipe: heavy haymaker shockwave"
tags: [vfx, recipe, impact, shockwave, heavy]
date: 2026-10-25
---
# Recipe: heavy haymaker shockwave

## Purpose
A T2 heavy punch: brief wind-up glint, a big contact pop, a 3D pressure ring along the punch axis, a ground-level ring and dust if near the floor, and quick dissipation. It should match the owner's liked look: curved directional shapes, expanding rings, a brief bright release, quick dissipation.

## Mechanism (own words)
Anticipation → impact → dissipation, with the impact frozen at peak during hit-stop, then released into the expanding wave. The shockwave grows hyperbolically (fast, then slow) and stays dimmer than the core (realtimevfx critique). Two ring families give depth: a **vertical pressure ring** facing the punch axis, and a **ground ring** lying on the floor.

## Roblox recipe
Contact attachment at the hit point, +Y along the punch direction. A ground attachment is placed at a downward raycast hit if the floor is within 4 studs. t=0 is contact.

| # | Layer | Settings | Timing |
|---|---|---|---|
| 0 | Wind-up glint (anticipation) | on VFX_RFist: T_Core, Size (0, 0) → (0.5, 1.2) → (1, 0), Lifetime 0.18, LockedToPart true, LightEmission 1, Brightness 2 | Emit(1) at −0.20 |
| 1 | Core flash (primary) | T_Core; Size (0, 1.5) → (0.08, 4.5) → (1, 5); Transparency (0, 0) → (0.25, 0) → (1, 1); Lifetime 0.16; LightEmission 1; Brightness 4; ZOffset 1.2; white → hero hue | Emit(1) at 0.00; TimeScale 0 during hit-stop (0.10 s) |
| 2 | Inner burst (energy body) | Grid4x4 OneShot burst flipbook, Size 4 → 6, Lifetime 0.3, Rotation (0, 360), LightEmission 1, ZOffset 0.9 | Emit(2) at 0.00 |
| 3 | Pressure ring, beam version | two semicircle Beams in the plane perpendicular to the punch ([rings](12%20Shockwaves%20and%20rings.md)), r 1 → 7 over 0.22 s (Quint Out), Width 0.8 → 0.2, Transparency 0.1 → 1, LightEmission 1 | 0.10 → 0.32 |
| 3b | Pressure ring, particle fallback | T_Ring, VelocityPerpendicular, Speed 0.01 along +Y, Size (0, 1) → (0.2, 10) → (1, 13), Lifetime 0.3 | Emit(1) at 0.10 |
| 4 | Forward cone streaks | T_Streak, VelocityParallel, Speed 50-80, SpreadAngle (15, 15), Drag 8, Squash 2.5 → 0.5, Lifetime 0.15-0.25 | Emit(12) at 0.10 |
| 5 | Ground ring (if floor near) | flat ring on the ground attachment, Size 2 → 14, Lifetime 0.4, LightEmission 0.6 | Emit(1) at 0.12 |
| 6 | Ground dust ring | Disc rim, ShapePartial 1, Speed 18-26, Drag 5, puff flipbook, Lifetime 0.5-0.8, LightEmission 0, LightInfluence 1 | Emit(18) at 0.12 |
| 7 | Arm trail | Trail on the forearm, Lifetime 0.15 | −0.12 → +0.04 |
| 8 | Light | PointLight Range 16, Brightness 0 → 4 → 0 over 0.15 s | 0.00 |
| 9 | Camera | shake A=0.2, d=0.18 s; FOV +3 (attacker and victim clients) | 0.10 |

Visible about 0.8 s; hard cleanup 1.1 s; about 40 particles plus 2 beams.

## Failure checklist
- The ring starts before contact or before hit-stop ends (should release at 0.10).
- Ring brighter or longer than the core (core 0.16 s; ring fades by 0.32 s).
- Ring always camera-facing (no orientation read).
- Ground ring spawned in mid-air when no floor is near.
- Dust lingers past 1 s.
- Total over about 120 particles.

## Sources
- [Realtime VFX lightning critique](https://realtimevfx.com/t/lightning-strike-stylized-what-do-you-guys-think-update/1972): hyperbolic shockwave, timing, competition with the core.
- [VFX Apprentice timing](https://www.vfxapprentice.com/blog/the-soul-of-effects-what-is-timing-in-vfx): anticipation, impact, dissipation.
- Roblox Beams guide (control points) and particle guide (shapes, orientation), local imports.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), VFX examples 2026-10-14; GL "layered impact stacks" line 2026-10-16.

## Evidence limits
An untested original recipe. The beam ring math and the VelocityPerpendicular orientation need Studio checks first.

## Next test
Record the haymaker from the attacker camera, the victim camera and a 90° side view at 60 fps. Confirm hierarchy in greyscale and that dissipation ends by 0.8 s.

Related: [Track index](INDEX.md) · [Shockwaves and rings](12%20Shockwaves%20and%20rings.md) · [Punch impact recipe](29%20Recipe%20punch%20impact.md)
