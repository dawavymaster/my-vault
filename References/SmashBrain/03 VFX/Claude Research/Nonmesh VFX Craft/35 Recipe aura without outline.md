---
title: "Recipe: aura without an outline"
tags: [vfx, recipe, aura, non-mesh, green-lantern]
date: 2026-10-25
---
# Recipe: aura without an outline

## Purpose
A body aura built from particles and beams, never a Highlight outline. The owner asked for exactly this for Green Lantern on 2026-10-17 ("remove the green outline and give him a green aura instead"). The same structure works for Goku-style or rage auras.

## Mechanism (own words)
An aura is a field around the body, not a shell over it. It needs:
- a rising perimeter around the stance;
- a different top and bottom (gathering base, shedding top);
- protected negative space around the face and hands;
- depth: particles in front of and behind the body.

Upright flames and licks should stay vertical when the camera orbits (FacingCameraWorldUp). Ambient auras are T0 or T1 in the hierarchy: faint in gameplay and stronger only during transformations or ultimates. Riot's secondary rules apply: lower value, lower opacity, simpler shapes.

## Roblox recipe
Carrier: VFX_AuraCarrier, an invisible, welded, massless part 3 x 5.5 x 2 centred on the torso. Hero colour C (Green Lantern: 60,255,110 with white 220,255,225 accents).

| # | Layer | Settings | Rate |
|---|---|---|---|
| 1 | Perimeter licks | Shape Cylinder, Surface, Outward, ShapePartial 0.7, EmissionDirection Top; texture: tall flame-free energy lick (hard-edged, 4x4 Loop flipbook at 12 fps, StartRandom); Orientation FacingCameraWorldUp; Speed 1-3; Acceleration (0, 5, 0); Size (0, 0.8) → (0.4, 1.6) → (1, 0.4); Squash (0, 0.5) → (1, 1.2); Transparency (0, 1) → (0.2, 0.55) → (0.8, 0.7) → (1, 1); Lifetime 0.4-0.6; LockedToPart true; LightEmission 1; LightInfluence 0; Brightness 1.2; ZOffset 0 | gameplay 14, power-up 40 |
| 2 | Base gather | Disc carrier at the feet radius 2.5, ShapePartial 1, Inward, Speed 3, Size 0.5, Lifetime 0.5, Transparency 0.6 → 1, LightEmission 1 | 8 |
| 3 | Shed motes (top) | Box Volume on the upper carrier, Speed 1, VelocityInheritance 0.3, Drag 2, Acceleration (0, 3, 0), LockedToPart false, Size 0.15-0.25, Lifetime 0.6-1.0, LightEmission 1 | 6 |
| 4 | Rising ribbons (power-up only) | 2-3 Beams from foot attachments to points 1.5 studs above the head, CurveSize 2, FaceCamera false, Segments 16, Width0 0.25 → Width1 0.02, TextureSpeed 2, attachments slowly orbiting at 60°/s | power-up |
| 5 | Ring glint (GL) | on the ring hand: T_Core small, LockedToPart true, Size 0.3 → 0.8, Lifetime 0.3, Brightness 2 | 3 |
| 6 | Optional ground glow | flat soft disc via VelocityPerpendicular, Size 5, Transparency 0.75, Lifetime 1.0 overlapping, LightEmission 1 | 1.2 |

**Protect the face:** cap the carrier height at the shoulders (the perimeter layer's spawn surface stops at the shoulders; licks rise past the head only at the edges). Set licks' Transparency to 0.55 or more in gameplay.

**Depth:** because emission is on the cylinder surface, licks spawn both in front of and behind the torso. Keep ZOffset 0 so the body occludes the back half naturally.

## Failure checklist
- A Highlight outline used instead (the owner rejected this for GL).
- The face or hands hidden by licks.
- A uniform cylinder that reads as an elevator tube (no top/bottom difference).
- Licks rolling with the camera (use FacingCameraWorldUp).
- Aura at power-up density during normal gameplay.
- Aura on characters in Gotham at full glow (owner: characters must not glow in Gotham; check map context).
- Using a flame flipbook for a non-fire hero.

## Sources
- Roblox particle guide (Cylinder needs a BasePart; ShapePartial; FacingCameraWorldUp), local import.
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): secondary layer rules.
- [DevForum: Lights, Camera, More Highlights](https://devforum.roblox.com/t/lights-camera-more-highlights/4061534): Highlight costs.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (GL aura 2026-10-17; Gotham no-glow), [Green Lantern](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Green%20Lantern.md), [charge aura recipe](../../Non-mesh%20Production/Design%20Recipes/02%20A%20charge%20aura%20that%20preserves%20the%20fighter.md).

## Evidence limits
An untested original recipe. Check the current GL live state in his hero note before proposing changes; this note authorizes no live edits.

## Next test
Record the aura on a dummy idling, running and in a power-up from the front, the back and the player's own camera. Confirm the face is readable in all three.

Related: [Track index](INDEX.md) · [Lantern energy recipe](37%20Recipe%20lantern%20energy.md) · [Emission shapes](16%20Emission%20shapes%20and%20spatial%20distribution.md)
