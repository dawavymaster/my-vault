---
title: Watertight meshes and backface culling
tags: [research, claude-campaign, track-o, blender, topology, normals, qa]
date: 2026-10-25
---
# Watertight meshes and backface culling

## Purpose
Prevent the most common visible import bug in SMASH: faces that vanish in Studio because they were single-sided or flipped.

## Mechanism
Roblox draws only the front side of each triangle (backface culling). Blender shows both sides by default, so a mistake can look fine in Blender and vanish in game. Roblox's specifications ask for watertight meshes: no exposed holes, no exposed backfaces, no zero-thickness geometry. The accessory tutorial closes the neck, waist and wrist openings of a shirt by extruding each hole inward and merging it to a point, so no interior is visible from any angle.

Polycount's topology page lists the related defects to avoid: T-vertices, doubled faces, gaps, flipped faces, internal unseen faces, floating vertices.

Roblox can render both sides with `DoubleSided`, but that doubles the cost and hides the defect rather than fixing it.

## Application to Smash Universe
The vault learned this on Kahndaq196 (see-through walls, floating battlements) and made backface-culled previews a rule ([Blender pipeline](../../Production%20Guides/Blender%20pipeline.md)). Concrete steps per asset:
1. **Close or thicken.** Capes, banners, shield faces, emblem plates: give them thickness (Solidify 0.03 to 0.08 stud, then apply) rather than leaving a single sheet. A 0.05-stud emblem plate is the lantern-method norm.
2. **Recalculate normals outside** (`bpy.ops.mesh.normals_make_consistent(inside=False)`), then check with the Face Orientation overlay: everything blue, nothing red.
3. **Merge by distance** (0.0001 to 0.01) to remove doubled vertices left by bevels and joins (`bpy.ops.mesh.remove_doubles`). The Roblox box-modelling tutorial uses 0.01.
4. **Delete hidden faces** that will never be seen (the bottom of a floor-bound statue, faces buried inside another mesh). This saves tris; but keep any face visible from cutscene cameras.
5. **Non-manifold check**: Select > All by Trait > Non Manifold should return nothing on closed objects.
6. **Preview with culling**: set `material.use_backface_culling = True` on every material and render from inside and outside.

## Failure checklist
- [ ] A cape or banner exported as a single-sided plane.
- [ ] Red faces in Face Orientation.
- [ ] Duplicate vertices along a joined seam, causing shading cracks.
- [ ] DoubleSided turned on to hide the problem.
- [ ] Deleted a "hidden" face that a cutscene camera sees.

## Sources
- [official] Roblox, General mesh specifications, https://create.roblox.com/docs/art/modeling/specifications. Read: watertight, no zero thickness.
- [official] Roblox, Make mesh watertight, https://create.roblox.com/docs/art/accessories/creating/watertight. Read in full.
- [official] Roblox, Box modeling, https://create.roblox.com/docs/art/accessories/creating-rigid/modeling-setup. Read: merge by distance 0.01.
- [community wiki] Polycount, Topology (Manifold Surfaces), http://wiki.polycount.com/wiki/Topology. Read.
- [official] Roblox, MeshPart API (DoubleSided), https://create.roblox.com/docs/reference/engine/classes/MeshPart. Read.
- [vault] 05 Models and Materials/Production Guides/Blender pipeline.md (single-sided rendering 2026-10-11). Read.

## Evidence limits
Steps are standard practice; the specific thickness values are proposals, not measured against the approved lantern skins.

## Next exercise
Add the non-manifold, face-orientation and duplicate-vertex checks to the validation script in [Automated asset validation script](69%20Automated%20asset%20validation%20script.md) and run it on one existing Skins327 piece.

Related: [Track O index](INDEX.md) · [Topology for static MeshParts](24%20Topology%20for%20static%20MeshParts.md) · [RenderFidelity DoubleSided and CastShadow](03%20RenderFidelity%20DoubleSided%20and%20CastShadow.md) · [Export checklist](72%20Export%20checklist.md)
