---
title: CollisionFidelity decision guide
tags: [research, claude-campaign, track-o, roblox, physics, collision, meshpart]
date: 2026-10-25
---
# CollisionFidelity decision guide

## Purpose
Pick the cheapest collision shape that still gives correct gameplay for each imported mesh, and know when a mesh should not collide at all.

## Mechanism
A MeshPart's visual triangles are not its physics shape. Studio builds a separate collision model, chosen by `CollisionFidelity`:
- **Box**: the bounding box. Cheapest. Fine for small or non-interactive objects; wrong for anything with a doorway or overhang, because players hit invisible air.
- **Hull**: one convex hull wrapping the mesh. Good for convex things with shallow dents (a crate, a rock, a barrel, a hammer head).
- **Default**: a voxel-based convex decomposition. Supports concavity roughly but can be inaccurate in holes, doorways and cavities.
- **PreciseConvexDecomposition**: many convex pieces computed with a HACD variant. Most accurate, most expensive, slowest to compute. Still not one-to-one with the visual.
- **Tunable**: exposes `CollisionPrecision` so precision can be traded against cost.

The collision geometry cannot be recomputed by script at runtime, which is why changing a MeshPart's mesh from code needs `AssetService:CreateMeshPartAsync(content, {CollisionFidelity = ...})` or `MeshPart:ApplyMesh()`. The vault already uses the first route in the Batcave workaround ([Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md)).

Roblox's environmental-art curriculum gives the reasoning pattern: walls that only need to stop movement can use Box; trims that players jump near should use Hull so they don't get stuck on the box; doorways need precise shapes so players pass through the opening; foliage gets `CanCollide = false`. Visualise with the Collision fidelity toggle in Studio's viewport Visualization Options.

## Application to Smash Universe
| Asset | Setting | Why |
|---|---|---|
| Held weapons, shields, skin pieces | `CanCollide = false`, `CanQuery = false`, `CanTouch = false`, Box | Welded to a character; combat uses hitbox code, not mesh contact |
| Cutscene-only props | `CanCollide = false`, Box | Never touched by players |
| Arena floor and large walls | Box, or simple invisible collision parts | Predictable footing for M1 strings and knockback |
| Arena trims, rubble, rocks players climb | Hull | Avoids invisible ledges |
| Arches, doorways, broken walls with holes | PreciseConvexDecomposition, or Default after checking | The opening must be walkable |
| Decorative clutter (coins, rags, papers) | `CanCollide = false` | Owner asked for visible clutter; it must not trip players |

The project already ships a collision JSON for maps and marks visual meshes `CanCollide false` ([Blender pipeline](../../Production%20Guides/Blender%20pipeline.md)). That is the strongest pattern: author collision as a few boxes, render with meshes.

Knockback launches are physics-heavy in a fighter. Concave precise collision on rubble causes characters to snag mid-flight. Prefer a hull or a box proxy.

## Failure checklist
- [ ] A doorway left on Box, so nobody can walk through.
- [ ] Hundreds of small props on PreciseConvexDecomposition.
- [ ] Held props colliding with the wielder or opponents.
- [ ] Collision checked only in edit mode; never walked or knocked into.
- [ ] CollisionFidelity changed by script expecting it to update.

## Sources
- [official] Roblox, CollisionFidelity enum, https://create.roblox.com/docs/reference/engine/enums/CollisionFidelity. Read the markdown: definitions of all five values.
- [official] Roblox, Meshes, https://create.roblox.com/docs/parts/meshes. Read: option summaries, Tunable and CollisionPrecision.
- [official] Roblox, Collisions, https://create.roblox.com/docs/workspace/collisions. Read the mesh-collision section: ordering by cost.
- [official] Roblox, Assemble an asset library, https://create.roblox.com/docs/tutorials/curriculums/environmental-art/assemble-an-asset-library. Read the CollisionFidelity, CanCollide and CanQuery sections: the wall/trim/doorway examples.
- [official] Roblox, MeshPart API, https://create.roblox.com/docs/reference/engine/classes/MeshPart. Read: MeshContent cannot be changed by script; CreateMeshPartAsync and ApplyMesh.

## Evidence limits
No timings were measured. The relative costs come from documentation ordering, not a SMASH profile.

## Next exercise
In a scratch copy of an arena, set one rubble cluster to each of the four fidelities, launch a test dummy into it, and record snagging and MicroProfiler physics time.

Related: [Track O index](INDEX.md) · [RenderFidelity DoubleSided and CastShadow](03%20RenderFidelity%20DoubleSided%20and%20CastShadow.md) · [Recipe - arena props and debris](55%20Recipe%20-%20arena%20props%20and%20debris.md) · [Recipe - modular building kit](56%20Recipe%20-%20modular%20building%20kit.md)
