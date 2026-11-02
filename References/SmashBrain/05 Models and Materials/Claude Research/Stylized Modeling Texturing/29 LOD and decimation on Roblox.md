---
title: LOD and decimation on Roblox
tags: [research, claude-campaign, track-o, lod, decimate, performance]
date: 2026-10-25
---
# LOD and decimation on Roblox

## Purpose
Clarify what level-of-detail means on Roblox (automatic, not artist-supplied) and when Blender's Decimate is the right tool.

## Mechanism
On most engines artists ship several LOD meshes. Roblox MeshParts don't take artist LODs; `RenderFidelity` decides: Automatic lowers detail beyond 250 and 500 studs, Performance lowers it more, Precise never lowers it. Models can also use `Model.LevelOfDetail` with streaming and SLIM for distant representation, which Roblox's performance guide mentions for crowded worlds.

So the artist's levers are: build an efficient base mesh, and choose RenderFidelity. Polycount gives one useful LOD-friendly habit that still applies to automatic reduction: straighten UV island perimeters, because dents along edges are more likely to show seams when a mesh is reduced.

**Decimate** in Blender (Collapse, Un-Subdivide, Planar) reduces triangle count automatically. Shedu (80.lv) used it on complex shapes. Collapse decimation tends to produce irregular triangles and can wreck UVs and shading on hard-surface models; Planar is gentler on flat architecture; Un-Subdivide only works on grid-like topology. `props_lib.decimate()` wraps it with an optional planar angle.

## Application to Smash Universe
- **Hero props and skin pieces**: never decimate the final mesh. Build low-poly by design ([Topology for static MeshParts](24%20Topology%20for%20static%20MeshParts.md)). Set Precise if detail must hold in wide shots.
- **Sculpted or generated organic pieces** (rocks, rubble, statues, foliage): decimate is appropriate. Decimate before UV unwrapping, then check silhouette and smoothness; owner rejects faceting, so stop before facets appear.
- **Generated meshes** (from AI generators or scans, if the owner ever approves those): decimate plus a manual cleanup pass is mandatory; they arrive far over budget.
- **Planar decimate** for map pieces with many coplanar faces left by booleans.
- Use the `Performance` RenderFidelity for distant decorative meshes rather than making a second, lower mesh.

## Failure checklist
- [ ] Collapse-decimated a hard-surface weapon, wrecking bevels.
- [ ] Decimated after UVs, stretching the texture.
- [ ] Made "LOD1" meshes that Roblox never uses.
- [ ] Decimated organics until faceted.
- [ ] Forgot that Automatic reduces detail on a silhouette that matters at range.

## Sources
- [official] Roblox, MeshPart RenderFidelity, https://create.roblox.com/docs/reference/engine/classes/MeshPart. Read.
- [official] Roblox, Design for performance (SLIM, LevelOfDetail mention), https://create.roblox.com/docs/performance-optimization/design. Read.
- [community wiki] Polycount, Texture Coordinates (straight UV perimeters for LODs), http://wiki.polycount.com/wiki/Texture_Coordinates. Read.
- [lead] 80.lv, Shedu Toro & Spirits, https://80.lv/articles/toro-spirits-making-a-hand-painted-prop-in-blender-and-3d-coat. Read via fetch.
- [official] Blender manual, Decimate modifier, https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/decimate.html (bundled copy). Read: Collapse, Un-Subdivide, Planar options.
- [vault] Blender/props_lib.py `decimate()`. Read.

## Evidence limits
The behaviour of Roblox's automatic reduction on specific meshes was not observed. The Blender manual (bundled copy, read) confirms the three modes, that Collapse has Symmetry and vertex-group controls, and that Decimate is "not usually used" on carefully built economical meshes; the remark about Collapse damaging hard-surface UVs and shading is from general experience, not the manual.

## Next exercise
Decimate a sculpted rubble rock at ratios 0.5, 0.25 and 0.1, render each at gameplay distance and close-up, and record the lowest acceptable ratio.

Related: [Track O index](INDEX.md) · [RenderFidelity DoubleSided and CastShadow](03%20RenderFidelity%20DoubleSided%20and%20CastShadow.md) · [Recipe - arena props and debris](55%20Recipe%20-%20arena%20props%20and%20debris.md) · [Triangle budgets by asset class](26%20Triangle%20budgets%20by%20asset%20class.md)
