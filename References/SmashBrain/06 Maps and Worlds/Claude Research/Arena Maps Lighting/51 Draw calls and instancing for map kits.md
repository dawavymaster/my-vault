---
title: Draw calls and instancing for map kits
tags: [roblox, performance, draw-calls, instancing, meshes, research, track-n]
date: 2026-10-25
---
# Draw calls and instancing for map kits

## Purpose
Keep SMASH's detailed Blender maps cheap to render on phones by making repeated meshes truly identical, so Roblox can instance them into one draw call. Re-imported duplicates silently multiply cost.

## Mechanism (own words)
**Draw calls**
- A draw call is one instruction batch from the engine to the GPU, and each carries overhead.
- Fewer per frame means faster rendering.
- Render Stats (Shift+F2) shows the counts.

**When Roblox instances meshes into one call.** Meshes must share the same `MeshContent`, plus:
- identical SurfaceAppearances, if present; otherwise
- identical TextureContent; or, with neither,
- identical Materials.

**Common problems**
- Dense object clusters.
- Decals, textures and particles that don't batch well. Property changes on ParticleEmitters can hurt a lot.
- **Missed instancing:** the same mesh imported several times with different asset IDs, often because a whole scene was imported at once instead of importing each asset once and duplicating it in Studio.
- Too many complex meshes, or too many set to `RenderFidelity = Precise`.

**Fixes from the docs**
- Upload each mesh once and duplicate it.
- Use packages.
- Rely on default frustum and occlusion culling (and portal or room culling indoors).
- Use LOD (SLIM, [53](53%20SLIM%20level%20of%20detail%20and%20the%20R6%20exclusion.md)).
- Use RenderFidelity Automatic or Performance.
- Combine groups of meshes into one asset late in production. The docs' tower example drops 8 draw calls to 1, at the cost of per-piece editing.

**Diagnostic script.** The docs provide a loop that prints `Name, MeshId` for every MeshPart. Repeated lines are good; many unique IDs under one name are likely duplicates. Valorant's team also uses instancing ("a pile of 20 rocks as one mesh") and tracks texture memory and draw-call data.

## Application to Smash Universe
SMASH specifics:
- Metropolis meshes are exported **in world position** with the prefix `M186_`/`M188_` and kept under 10k triangles each.
- Building meshes use **RenderFidelity Precise** with Model LOD disabled, because the owner rejected blurry pop-in.
- Gotham rebuilds 1,982 baked meshes on the client from binary data.

**Risks and proposals:**
1. **World-position export breaks instancing.** If every lamp post, bench or window is baked at its world location into a unique mesh, each one becomes a unique MeshId, which means no instancing. Proposal: repeated props (lamps, benches, hydrants, palms, braziers, crates) are exported **once at the origin** and placed in Studio from a layout JSON (positions, rotations). Only unique architecture stays world-baked.
2. **Precise everywhere is costly.** Keep Precise for hero landmarks and near-field facades. Set small props and distant skyline meshes to Automatic. This doesn't conflict with the owner's no-blur rule if props are small; verify visually ([56](56%20Shadow%20and%20light%20budgets%20across%20quality%20levels.md), [57](57%20Map%20performance%20measurement%20protocol.md)).
3. **Audit per map (read-only):** run the docs' MeshId loop grouped by name, and report names with more than one MeshId.
4. **Baseline target (from the docs' example, not a rule):** under about 1,000 draw calls and 1,000,000 triangles in the heaviest view on the chosen baseline phone, with headroom left for 6 fighters plus VFX.
5. **Particles are draw calls too.** Ambient map particles (dust, rain, embers) should be few emitters with stable properties. Don't animate emitter properties every frame.
6. **Combine late:** clusters of small unique deco pieces on one facade can be merged in Blender at the end, once the layout is locked.

## Failure checklist
- [ ] The same prop with several MeshIds.
- [ ] Repeated props baked in world position.
- [ ] RenderFidelity Precise on hundreds of small props.
- [ ] Draw calls not measured in the heaviest view.
- [ ] Ambient emitters with per-frame property changes.
- [ ] Merging meshes before the layout is final.

## Sources (what was read)
- Roblox, [Improve performance](https://create.roblox.com/docs/performance-optimization/improve): draw calls, instancing conditions, common problems, mitigation, the MeshId script.
- Roblox, [Optimize your experience](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/optimize-your-experience): duplicate textures, combining geometry (8 to 1 draw calls).
- Roblox, [Design for performance](https://create.roblox.com/docs/performance-optimization/design): the 1,000 draw calls / 1,000,000 triangles example.
- Riot, [The Art of VALORANT Map Environments](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/): instancing.
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md), [Gotham City](../../SMASH%20Maps/Gotham%20City.md).

## Evidence limits
- No draw-call measurement of SMASH maps was taken.
- Whether Metropolis props are unique world-baked meshes wasn't verified.

## Next exercise
In Studio during Play, read Render Stats (Shift+F2) at the busiest Metropolis view. Then run the MeshId audit and report the duplicate counts.

Related: [61 Packages as the map asset backbone](61%20Packages%20as%20the%20map%20asset%20backbone.md) · [57 Map performance measurement protocol](57%20Map%20performance%20measurement%20protocol.md) · [58 Modular kit design for Roblox maps](58%20Modular%20kit%20design%20for%20Roblox%20maps.md) · [INDEX](INDEX.md)
