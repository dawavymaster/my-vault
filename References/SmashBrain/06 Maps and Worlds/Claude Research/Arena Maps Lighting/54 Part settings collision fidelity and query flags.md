---
title: Part settings - collision fidelity and query flags
tags: [roblox, performance, collision, physics, meshes, research, track-n]
date: 2026-10-25
---
# Part settings: collision fidelity and query flags

## Purpose
A per-asset settings sheet for SMASH map parts and meshes (Anchored, CanCollide, CanTouch, CanQuery, CastShadow, DoubleSided, CollisionFidelity, RenderFidelity). Each setting has a cost and a gameplay effect: hitboxes, raycasts and camera.

## Mechanism (own words)
From Roblox's environmental-art asset library chapter:

| Property | Effect | Guidance |
|---|---|---|
| **Anchored** | removes the part from the physics simulation | anchor everything that doesn't move; the sample anchors everything except doors |
| **CanCollide** | the part blocks other bodies | turn off for things nobody touches (foliage) |
| **CanTouch** | Touched and TouchEnded events are checked | only on parts that must trigger events |
| **CanQuery** | the part takes part in raycasts and spatial queries | turn off where queries don't need it; keep walls queryable |
| **CastShadow** | the part casts shadows | costs more on complex meshes; drop it on small or far parts where shadows aren't missed (edge foliage) |
| **DoubleSided** | renders both faces | for cards like leaves; costs double |
| **CollisionFidelity** | how closely collision matches the mesh | Default is close to the shape; Hull is simpler; Box is a bounding box; precise options exist. Use Box or Hull where precision isn't needed, but Box on trims makes players bump air near walls, so Hull is better there |

The improve-performance guide adds:
- RenderFidelity Precise on many meshes is costly.
- Too many parts in one Model can trigger cluster rebuilds.
- Skinned MeshParts moving without a Humanoid force cluster rebuilds.

## Application to Smash Universe
SMASH map practice (vault): visual meshes are `CanCollide = false`, with invisible collision boxes generated from each builder's JSON (Metropolis, Kahndaq), and Gotham builds invisible collision on the server.

**Settings sheet (proposal):**

| Asset class | Anchored | CanCollide | CanTouch | CanQuery | CastShadow | CollisionFidelity |
|---|---|---|---|---|---|---|
| Visual building mesh (has a collision proxy) | yes | **no** | no | **no** (the proxy answers queries) | yes near field, no for skyline | n/a |
| Invisible collision proxy box | yes | yes | no | **yes** (hitbox and camera rays) | no | Box (it is a box) |
| Floor / road | yes | yes | no | yes | no (floors receive, rarely cast) | Box or Default |
| Small street props (benches, bins) | yes | yes if in a lane, else no | no | yes if it blocks, else no | yes near, no far | Hull |
| Foliage, flags, cloth | yes | no | no | no | near field only | n/a |
| Destructible pieces | yes until broken | yes | only if the break system needs it | yes | yes | Hull |
| Skyline / backdrop | yes | no | no | no | no | n/a |
| Barrier walls (ForceField) | yes | yes | no | yes | no | Box |

**Why CanQuery matters for SMASH:**
- Combat hitboxes and camera occlusion use raycasts and shape queries.
- A visual mesh with CanQuery on and a slightly different shape from its proxy causes "hit the wall that isn't there" or camera snaps on decorative trims.
- Make proxies the **only** queryable world geometry, then hitboxes, camera and ArenaBotBrain pathing all agree ([Sightline corridors and cover that agree with queries](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Sightline%20corridors%20and%20cover%20that%20agree%20with%20queries.md)).

**Cost:** turning off CanTouch and CanQuery on thousands of decorative meshes reduces per-frame bookkeeping. Turning off CastShadow on small far props helps keep shadows on at mid quality.

## Failure checklist
- [ ] Visual mesh and proxy both CanQuery, giving double hits or camera jitter.
- [ ] CanTouch left on for every decorative part.
- [ ] Box collision on curved trims, so fighters bump air.
- [ ] Unanchored decorative parts.
- [ ] CastShadow on skyline meshes.
- [ ] Precise RenderFidelity on hundreds of small props.

## Sources (what was read)
- Roblox, [Assemble an asset library](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/assemble-an-asset-library): read the physics and rendering parameters section.
- Roblox, [Improve performance](https://create.roblox.com/docs/performance-optimization/improve): rendering problems and mitigation.
- Roblox, [Optimize your experience](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/optimize-your-experience): reviewing parameters late in production.
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md) (collision boxes from JSON), [Gotham City](../../SMASH%20Maps/Gotham%20City.md).

## Evidence limits
- The current per-asset flag states weren't audited.
- How SMASH hitboxes query (raycast vs overlap, and which collision groups) is track K's area and wasn't checked.

## Next exercise
Read-only Studio script: count per map the BaseParts where `CanQuery = true` and `Transparency < 1` and `CanCollide = false` (visual meshes still queryable). Report the totals.

Related: [06 Cover in a melee-first brawler](06%20Cover%20in%20a%20melee-first%20brawler.md) · [56 Shadow and light budgets](56%20Shadow%20and%20light%20budgets%20across%20quality%20levels.md) · [51 Draw calls and instancing](51%20Draw%20calls%20and%20instancing%20for%20map%20kits.md) · [INDEX](INDEX.md)
