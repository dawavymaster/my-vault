---
title: "Recipe: ground slam dust and debris"
tags: [vfx, recipe, slam, dust, debris, non-mesh]
date: 2026-10-25
---
# Recipe: ground slam dust and debris

## Purpose
A slam or landing impact (Hulk-style smash, superhero landing, G knockdown follow-up) that shows the floor took the hit: a flash on the floor, a ground ring, a dust billow, ballistic debris, and fast cleanup (owner: craters and cracks clear fast).

## Mechanism (own words)
The floor is the canvas: the effect starts **on the surface** and pushes outward and up. Anime debris launches on clean arcs and lands; smoke billows fast, then slows (Nakamura and Gilland lessons). Particle debris is the default; physical rock models would break the non-mesh rule unless the owner approves. Dust colour follows the floor material.

## Roblox recipe
Raycast down from the slam point to get the floor position, normal and material. Build a ground attachment with +Y = the normal. t=0 is the contact frame.

| # | Layer | Settings | Timing |
|---|---|---|---|
| 1 | Floor flash (primary) | flat T_Core via VelocityPerpendicular (Speed 0.01 along the normal), Size (0, 2) → (0.1, 8) → (1, 9), Transparency (0, 0) → (0.3, 0.2) → (1, 1), Lifetime 0.18, LightEmission 1, Brightness 3, ZOffset 0.3 | Emit(1) at 0.00 |
| 2 | Crack flash | flat crack-star texture (Grid2x2, StartRandom, Framerate 0), Size 7, Transparency (0, 0) → (0.5, 0.3) → (1, 1), Lifetime 0.6, LightEmission 0, LightInfluence 1, dark tint | Emit(1) at 0.00 |
| 3 | Ground ring | flat T_Ring, Size (0, 2) → (0.15, 14) → (1, 18), Lifetime 0.4, LightEmission 0.7 | Emit(1) at 0.02 |
| 4 | Dust billow | Disc carrier 6x0.2x6, ShapePartial 0.7, Outward, Speed 10-18, SpreadAngle (10, 10), Drag 4, Acceleration (0, 1.5, 0), Size (0, 1.5) → (0.3, 3.5) → (1, 5), Transparency (0, 0.9) → (0.08, 0.3) → (0.7, 0.75) → (1, 1), Lifetime 0.7-1.2, puff Grid4x4 OneShot BlendFrames, LightEmission 0, LightInfluence 1, colour from material | Emit(16) at 0.03 |
| 5 | Upward dust column | Cylinder carrier 3x1x3, Volume, Speed 12-20 up, Drag 3, Size 2 → 4, Lifetime 0.5-0.8 | Emit(6) at 0.03 |
| 6 | Debris | T_Shard Grid2x2 StartRandom Framerate 0, Size 0.3-0.7, Speed 22-38, SpreadAngle (40, 40) around the normal, Acceleration (0, −60, 0), RotSpeed (−400, 400), Lifetime 0.7-0.95, Transparency 0 then 1 at 0.9, LightInfluence 1 | Emit(12) at 0.00 |
| 7 | Small sparks (stone) | T_Streak, VelocityParallel, Speed 30-45, Drag 8, Lifetime 0.15, warm white | Emit(6) at 0.00 |
| 8 | Light and camera | PointLight Range 18 flash 0.15 s; shake A=0.5, d=0.35 s; nearby clients A=0.15 | 0.00 |

Material colour table (Color3 RGB): Concrete 150,145,135 · Grass 105,110,70 · Sand 200,180,140 · Wood 120,90,60 · Asphalt 80,80,85 · Snow 230,235,240.

Visible about 1.1 s; hard cleanup 1.4 s; about 45 particles.

## Failure checklist
- Debris floating, or still visible after landing.
- Dust colour wrong for the floor.
- Crack mark lingering more than about 0.6 s (owner: clear fast).
- Effect floating when the slam happens mid-air (skip ground layers when the raycast misses).
- Rock models used without owner approval.
- Screen shake on far-away players at full strength.

## Sources
- Yutaka Nakamura and Animetudes search-result summaries (debris arcs, simple smoke shapes); [Wave Motion Cannon Mob Psycho flames](https://wavemotioncannon.com/2016/09/18/articulating-mob-psychos-flames/).
- Roblox particle guide (Disc and Cylinder shapes, Drag, Acceleration) and custom particle tutorial (smoke sizes 3 → 10, Acceleration drift), local imports.
- [Game Developer: improving combat impact](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games): dirt particles, camera shift for vertical slams.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (craters clear fast; non-mesh 2026-10-17).

## Evidence limits
An untested original recipe. Material colours are estimates; sample the real arena floors.

## Next test
Slam onto 3 floor materials in a test place. Record a side view and the player camera, and confirm debris landing and dust fade times against the table.

Related: [Track index](INDEX.md) · [Anime smoke, debris and dust](11%20Anime%20smoke%20debris%20and%20dust.md) · [Shockwaves and rings](12%20Shockwaves%20and%20rings.md)
