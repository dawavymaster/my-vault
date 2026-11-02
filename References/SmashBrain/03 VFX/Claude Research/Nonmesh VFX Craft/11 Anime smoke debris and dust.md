---
title: Anime smoke, debris and dust
tags: [vfx, anime, smoke, debris, dust]
date: 2026-10-25
---
# Anime smoke, debris and dust

## Purpose
Make ground contact, slams and explosions read as physical, using stylized non-mesh smoke and debris that suit the cel look. Rock debris sits in a grey zone: see the rule below.

## Mechanism (own words)
- Yutaka Nakamura is known for very detailed, often cubic debris ("Yutapon cubes"). He cited Yasuo Otsuka's work as an influence.
- Animetudes' analysis says his fire and smoke are fundamentally simple flat colour spreads, made convincing by fluid motion rather than elaborate line work. His effects often run on 1s and 2s.
- Mob Psycho's flames are drawn like liquid, animated on ones (a new pose almost every frame), with updraft-like tails and wisps that follow the action.
- Joseph Gilland's *Elemental Magic* (former Disney effects animator) teaches smoke, fire, water and explosions through design, scale and perspective, energy, action path and timing.

The shared lesson: **simple shapes, strong motion arcs, clear phases.** Smoke billows out fast, then slows and drifts. Debris launches on clean ballistic arcs and lands, it doesn't float.

**Debris rule for SMASH.** The owner's 2026-10-17 rule makes all effect elements non-mesh, including dust. Rock chunks are a borderline case:
- **Default:** particle debris (T_Shard flipbook sprites with gravity).
- **Physical part debris:** only as a deliberate, owner-approved exception. Note it in the hero note if used.

## Roblox recipe
**Dust billow (ground contact):** ParticleEmitter on a flat, invisible carrier part at the ground point.
- `Shape` Disc, `ShapeStyle` Surface, `ShapePartial` 0.7 (an annulus, so the dust starts outside the feet), `ShapeInOut` Outward, `EmissionDirection` Top.
- `Emit(10-18)`, `Speed` 8-16, `SpreadAngle` (10, 10), `Drag` 4 (strong braking, so dust shoots out fast then drifts slowly; confirm the units per [motion controls](17%20Particle%20motion%20controls.md)), `Acceleration` (0, 1.5, 0).
- `Lifetime` (0.6, 1.1), `Size` (0, 1.2) → (0.3, 3.0) → (1, 4.0) with envelope 0.5, `Rotation` (0, 360), `RotSpeed` (-40, 40).
- `Transparency` (0, 0.9) → (0.08, 0.35) → (0.7, 0.75) → (1, 1).
- `Color` sampled from the floor material (concrete RGB 150,145,135; dirt 120,95,70), `LightEmission` 0, `LightInfluence` 1.
- `FlipbookLayout` Grid4x4 OneShot puff with BlendFrames true.

**Debris spray:**
- `Emit(8-14)`, T_Shard Grid2x2 with StartRandom true and Framerate 0, `Size` 0.25-0.6.
- `Speed` 20-35, `SpreadAngle` (35, 35) up and away from the impact normal, `Acceleration` (0, -60, 0) for a heavy fall, `Drag` 0.5.
- `RotSpeed` (-360, 360), `Lifetime` 0.6-0.9, Transparency 0 until 0.8 then 1, `LightInfluence` 1.

**Cel-flat smoke:** use a hard-edged two-tone puff texture (light top, shadow bottom painted in) with `LightInfluence` 0.3 so the painted shading dominates.

## Failure checklist
- Dust that rises uniformly like steam (needs Drag for the fast-out, slow-drift curve).
- Debris that floats (Acceleration too low) or never lands.
- Pure black smoke.
- Smoke colour ignores the floor material.
- Craters or residue lingering (owner: clear fast).
- Debris counts multiplied across many hits on mobile.

## Sources
- [Yutaka Nakamura (Wikipedia)](https://en.wikipedia.org/wiki/Yutaka_Nakamura) and [Animetudes: the Kanada style now](https://animetudes.com/2021/07/09/the-kanada-style-now/): search-result summaries (cubic debris, simple colour spreads, frame rates). Pages not read in full.
- [Wave Motion Cannon: Mob Psycho flames](https://wavemotioncannon.com/2016/09/18/articulating-mob-psychos-flames/): read.
- [Elemental Magic (O'Reilly listing)](https://www.oreilly.com/library/view/elemental-magic/9780240811635/): search-result summary of contents.
- Roblox particle emitter guide and reference (Disc ShapePartial = annulus; Drag = exponential half-speed decay): local imports.
- Vault: [Blade speed, contact sparks and ground dust](../../Non-mesh%20Production/Design%20Recipes/06%20Blade%20speed%20contact%20sparks%20and%20ground%20dust.md).

## Evidence limits
No anime footage was watched in this track. Style claims rest on article text, so pair this note with actual reference clips from the vault before authoring.

## Next test
Slam a test rig on concrete with the dust and debris recipe. Record a side view at normal speed and check that debris lands within 0.9 s and dust has fully faded by 1.1 s.

Related: [Track index](INDEX.md) · [Ground slam recipe](32%20Recipe%20ground%20slam%20dust%20and%20debris.md) · [Emission shapes](16%20Emission%20shapes%20and%20spatial%20distribution.md)
