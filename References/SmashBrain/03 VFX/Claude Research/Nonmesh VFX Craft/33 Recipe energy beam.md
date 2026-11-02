---
title: "Recipe: energy beam"
tags: [vfx, recipe, beam, energy, non-mesh]
date: 2026-10-25
---
# Recipe: energy beam

## Purpose
A directed energy beam (heat vision, Kamehameha-type blast, repulsor beam, Mogo-scale ultimate) with a clear source, travel, contact and exit.

## Mechanism (own words)
A beam tells a three-part sentence: **source** (charge glow at the eyes or hands), **travel** (a core with flow from source to target), **contact** (splash, ground scorch, sparks), then shutdown. The leading tip and the source are the brightest; the body scrolls toward the target so the direction reads even in a still frame (Riot movement rule). A beam is a surface, so build thickness with a core plus a shell plus particles along the path, and use FaceCamera for gameplay so it never vanishes edge-on. Cinematic beams can be enormous and lit along their length (owner: Mogo blast much larger, seen at an angle that shows scale, lasting longer).

## Roblox recipe
Attachments: A0 at the source socket (VFX_Eyes or VFX_RFist) and A1 at the target point (raycast hit, updated each frame on the client). All Beams use A0 → A1 so positive TextureSpeed flows to the target.

| # | Layer | Settings | Timing (t=0 = fire) |
|---|---|---|---|
| 1 | Source charge | on A0: T_Core soft, LockedToPart true, Size 0.4 → 1.6, Rate 20, Lifetime 0.2, LightEmission 1; inward sparks (Sphere carrier r 1.5, Inward, Speed 6, Lifetime 0.22) | −0.35 → 0 |
| 2 | Core beam (primary) | Width0 1.0, Width1 0.8, T_BeamCore, TextureMode Wrap, TextureLength 4, TextureSpeed 4, LightEmission 1, LightInfluence 0, Brightness 3, FaceCamera true, Segments 10, Color white → hero hue at the far end | Enabled 0 → end; Width grows 0 → 1.0 over 0.06 s |
| 3 | Shell beam | Width0 2.6, Width1 2.0, soft streaky texture, TextureSpeed −1.5 (counter-flow turbulence), Transparency 0.45, ZOffset 0.05 | same; fades in over 0.1 s |
| 4 | Spiral ribbons (optional, T3/T4) | 2 Beams with intermediate attachments rotating around the axis at 360°/s, Width 0.2, Segments 16 | full power only |
| 5 | Muzzle ring | at A0, VelocityPerpendicular along the beam axis, T_Ring, Size 1 → 4, Lifetime 0.2 | Emit(1) every 0.15 s |
| 6 | Path motes | Box carrier stretched along the beam (resized each frame), Volume, Speed 2, Lifetime 0.3, Size 0.2, LightEmission 1 | Rate 30 |
| 7 | Contact splash | at A1: T_Core Size 3 → 4 flicker (Rate 12, Lifetime 0.12); streaks VelocityParallel SpreadAngle (60, 60) away from the surface, Speed 30, Rate 40; flat scorch ring on the surface (VelocityPerpendicular along the normal) | while firing |
| 8 | Contact light | PointLight at A1 Range 14, Brightness 2.5, flicker ±0.5 | while firing |
| 9 | Shutdown | core Width → 0 over 0.1 s; shell Transparency → 1 over 0.2 s; disable rates; final contact puff Emit(6) smoke | end → end + 0.4 |

Gameplay beam: about 30-50 live particles plus 2 beams. Cinematic Mogo-scale: Width 12-30, 3 PointLights along the length, a camera angle at 30-45° to the axis, a longer hold, and atmospheric dust on the ground beneath.

## Failure checklist
- Texture flows backwards (A0 at the target).
- Beam vanishes edge-on (FaceCamera false in gameplay).
- No contact layer, so the beam seems to pass through the target.
- Contact attachment not updated, so the beam ends in empty air when the target moves.
- Beam starts at full width with no source charge or growth.
- Shell brighter than the core.

## Sources
- Roblox Beam reference and laser trap tutorial, local imports (control points, TextureSpeed direction A0 → A1, FaceCamera; official laser values Width 4, LightEmission 0.5, TextureSpeed 2).
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): leading-tip brightness, illumination gradient.
- Vault: [A directed beam with source, travel and contact](../../Non-mesh%20Production/Design%20Recipes/03%20A%20directed%20beam%20with%20source%20travel%20and%20contact.md); [three beam treatments](../../Non-mesh%20Production/Visual%20Studies/01%20Three%20beam%20treatments%20and%20their%20competing%20shapes.md); Mogo line in [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
An untested original recipe. Read the vault's beam visual studies (which sampled real showcase frames) before authoring.

## Next test
Fire a 40-stud gameplay beam at a moving dummy. Record the caster camera, a side view and the victim camera, and check flow direction, contact tracking and shutdown.

Related: [Track index](INDEX.md) · [Beams](20%20Beams%20curves%20segments%20and%20scrolling.md) · [Lantern energy recipe](37%20Recipe%20lantern%20energy.md)
