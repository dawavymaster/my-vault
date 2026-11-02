---
title: K08 Spatial query reference for melee
tags: [research, combat, hitbox, spatial-query, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K08 Spatial query reference for melee

**Purpose:** one table of every Roblox hit-detection query, what it really tests, and when each is right for an M1, an X/C/V, a projectile or a G. Read before choosing or changing a hitbox.

## Mechanism

| Query | Shape | Returns | Initial overlap? | Accuracy | Limits | Thread-safe |
|---|---|---|---|---|---|---|
| `Raycast(origin, dir, params)` | Line (or sphere if `Margin > 0`) | First hit | n/a | Exact on geometry | 1024-stud direction (shared cast limit) | Yes |
| `Spherecast(pos, r, dir, params)` | Swept sphere | First hit | **No** | Exact | r up to 256, distance up to 1024 | Yes |
| `Blockcast(cf, size, dir, params)` | Swept box | First hit | **No** | Exact | size up to 512, distance up to 1024 | Yes |
| `Shapecast(part, dir, params, cfOverride?, sizeOverride?)` | Swept copy of a part's real shape | First hit | **No** | Exact | part must not be Terrain; very large parts may fail | **No** |
| `GetPartBoundsInBox(cf, size, params)` | Box | Every part whose **bounding box** overlaps | Yes | Bounding box only | MaxParts optional | Yes |
| `GetPartBoundsInRadius(pos, r, params)` | Sphere | Every part whose bounding box overlaps | Yes | Bounding box only | MaxParts optional | Yes |
| `GetPartsInPart(part, params)` | A real part's exact volume | Every part sharing space | Yes | Exact | part must be in the same WorldRoot | Yes |

Key consequences:
- **Casts return one hit and skip anything already inside the shape at the start.** A punch cast that starts inside the enemy's torso misses (the "up close it doesn't work" complaint on the DevForum). Pair casts with an overlap check at the start position ([K12](K12%20Swept%20melee%20hitboxes.md); also [EP44](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP44%20Swept%20contacts%20and%20the%20initial%20overlap%20blind%20spot.md)).
- **Casts stop at the first part**, so a cast hits one target. Multi-target attacks need overlaps or repeated casts with the hit target added to the exclude list.
- **Bounds queries over-report** on rotated or round parts. For R6 boxes this error is small; treat results as candidates and filter by model.
- **Overlap queries are instantaneous.** Between two server frames a fast limb can pass through a target; sample every frame of the active window or sweep.
- `Touched` is owner-driven and spoofable, so it is not a combat hit source.

## Application to Smash Universe

| Move type | Query |
|---|---|
| M1 (short reach, fast) | Box overlap at the fist each server frame of the active window, or the current math cone ([K13](K13%20Math%20cone%20hit%20tests.md)) plus LOS |
| X/C/V dash strike, carry, lunge | Spherecast along the body's motion between frames plus a start overlap |
| Projectiles | Stepped spherecast each frame ([K17](K17%20Projectile%20hit%20detection.md)) |
| Ground slam, AoE, G burst | Radius overlap plus line-of-sight raycast per target ([K18](K18%20Area%20abilities%20with%20line%20of%20sight.md)) |
| Lantern constructs (mesh allowed) | `GetPartsInPart` with the construct's collision part |

## Failure checklist
- A Spherecast hitbox with no start-overlap check.
- One cast expected to hit a crowd.
- Bounds query result used as "hit" without mapping part to character and deduplicating.
- Relying on `Touched` for damage.

## Sources
- [WorldRoot reference](https://create.roblox.com/docs/reference/engine/classes/WorldRoot): read Raycast, Blockcast, Spherecast, Shapecast, GetPartBoundsInBox, GetPartBoundsInRadius, GetPartsInPart (descriptions, parameter limits, thread safety).
- [RaycastParams reference](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams): read Margin and SizeGradient.
- [Introducing Shapecasts (DevForum announcement)](https://devforum.roblox.com/t/introducing-shapecasts/2320655): read the post (initial-overlap rule, cost grows with size and length).
- [DevForum: most ideal way for a melee system](https://devforum.roblox.com/t/what-is-the-most-ideal-way-for-a-melee-system/3915571): community lead on single-hit casts and preferring box bounds.
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership): Touched is tied to ownership.

## Evidence limits
No timing benchmarks were run on these queries.

## Next exercise
Build a test bench in a throwaway place: an R6 dummy, a punch origin 1 stud inside its torso, and print what each query returns.

Related: [K Combat Systems Engineering](INDEX.md) · [K09 Query params configuration](K09%20Query%20params%20configuration.md) · [K10 Hurtbox model for blocky R6](K10%20Hurtbox%20model%20for%20blocky%20R6.md) · [Hit geometry and visible attack promises](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Hit%20geometry%20and%20visible%20attack%20promises.md)
