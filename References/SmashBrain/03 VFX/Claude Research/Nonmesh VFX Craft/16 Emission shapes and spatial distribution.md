---
title: Emission shapes and spatial distribution
tags: [vfx, roblox, particleemitter, shape, depth]
date: 2026-10-25
---
# Emission shapes and spatial distribution

## Purpose
Use Shape, ShapeStyle, ShapeInOut and ShapePartial to give effects real 3D origins and depth: auras around a body, rims of dust, cones of sparks. This is the main tool for the owner's "real origin, depth and direction" rule.

## Mechanism (own words)
From the official guide:
- `Shape` is Box, Sphere, Cylinder or Disc.
- `ShapeStyle` Volume emits anywhere inside; Surface emits only on the outside.
- `ShapeInOut` controls direction: Outward, Inward or InAndOut.
- `ShapePartial` has a different meaning per shape:
  - Cylinder: scales the top radius (0 = cone).
  - Disc: scales the inner radius (1 = rim only, between = annulus).
  - Sphere: scales the hemisphere angle (1 full, 0.5 dome, 0 north pole only).

The emitter's parent part sets the shape's dimensions. **Sphere and Cylinder display incorrectly on an Attachment, so parent them to a BasePart.** Particles are still flat sprites. The shape gives a spatial **distribution** of sprites, not volumetric rendering (the vault's 2026-10-16 atlas makes the same point).

## Roblox recipe: shape lookup
| Effect | Carrier part (invisible, CanCollide/CanQuery/CanTouch false, Massless, welded) | Shape settings |
|---|---|---|
| Aura shell around an R6 body | 3 x 5.5 x 2 studs centred on the torso | Cylinder, Surface, Outward, ShapePartial 0.6 (narrower top), EmissionDirection Top |
| Inward gather (charge) | Sphere 7 studs | Sphere, Surface, **Inward**, Speed 8-14, Lifetime chosen so particles reach the centre: lifetime ≈ radius / speed |
| Ground dust ring | Disc 6 x 0.2 x 6 | Disc, Surface, ShapePartial 0.8 (annulus), Outward |
| Spark cone on a punch | 0.5 stud part at the fist | Box, Volume, SpreadAngle (20,20), EmissionDirection Front |
| Upward ground eruption | Cylinder 4 x 1 x 4 | Cylinder, Volume, ShapePartial 1, EmissionDirection Top |
| Dome splash | Sphere 3 studs | Sphere, Surface, ShapePartial 0.5, Outward |

Inward-gather timing: with Drag 0 and Speed v from radius r, particles reach the centre at t = r / v. Set Lifetime slightly shorter (0.9·r/v) so they vanish just before crossing the centre and don't fly out the other side.

## Failure checklist
- A Sphere shape on an Attachment, so the distribution looks wrong.
- Carrier part visible, colliding or massive (it changes physics: set Massless, CanCollide false, Transparency 1).
- Inward particles overshoot through the centre (lifetime too long).
- The aura distribution covers the face (use ShapePartial or a shorter carrier to protect the head; see [aura recipe](35%20Recipe%20aura%20without%20outline.md)).
- Carrier welded with the wrong offset after a character scale change.

## Sources
- Roblox particle emitter guide, local import `.../Documents/effects/particle-emitters.md`: Shape, ShapeStyle, ShapeInOut, ShapePartial semantics and the Attachment warning. Online: https://create.roblox.com/docs/effects/particle-emitters#shape
- ParticleEmitter reference (ShapePartial per shape), local import.
- Vault: [A charge aura that preserves the fighter](../../Non-mesh%20Production/Design%20Recipes/02%20A%20charge%20aura%20that%20preserves%20the%20fighter.md) (carrier and negative-space principles).

## Evidence limits
The carrier sizes are proposals for an R6 body about 5 studs tall. The r/v lifetime rule ignores Drag and Acceleration; recompute if those are non-zero.

## Next test
Build the inward-gather sphere at r=3.5 and v=10 with Lifetime 0.32. Record and confirm no particle crosses the centre.

Related: [Track index](INDEX.md) · [ParticleEmitter property atlas](15%20ParticleEmitter%20property%20atlas.md) · [Attachments as VFX rigs](22%20Attachments%20as%20VFX%20rigs.md)
