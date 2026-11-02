---
title: glTF as an FBX alternative
tags: [research, claude-campaign, track-o, roblox, gltf, fbx, pipeline, experiment]
date: 2026-10-25
---
# glTF as an FBX alternative

## Purpose
Record that Roblox's own Blender guide names glTF as a way to avoid FBX scaling steps, and set up a fair test of whether it would remove SMASH's 100x and 180° import corrections.

## Mechanism
FBX stores units and an axis convention in its header, and each application interprets them differently. Blender offers several ways to bake the unit scale (All Local, FBX Units Scale, Custom, All). Roblox's Blender page recommends Apply Scalings = FBX Unit Scale with other scales at 1.0, and offers two fallbacks (export scale 0.01, or scene unit scale 0.01), each with drawbacks. It then states that glTF (.gltf/.glb) avoids these extra scaling steps.

glTF is defined as metres and Y-up with a fixed forward direction, so there is less room for interpretation. Blender's glTF exporter converts from Blender's Z-up automatically (the "+Y Up" option). Studio's importer accepts .gltf and .glb with meshes, hierarchies, PBR textures, cages, rigs and vertex colours.

Differences in what Studio creates:
- FBX: one Model with MeshParts directly inside.
- glTF: one Model, then a child Model per glTF mesh, each with one MeshPart per primitive (a primitive is one material slot). Name collisions between a node and its mesh get a `_Node` suffix.

Studio can also export glTF (beta at time of reading), which allows round trips of assets you own. It doesn't export animation, and Marketplace or acquired Creator Store assets can't be exported.

## Application to Smash Universe
SMASH's pipeline is FBX-centred: `merge_fbx.py`, `split_fbx.py`, `strip_tex.py`, `fbx_truth.py` and installers that set sizes from truth.json ([Blender pipeline](../../Production%20Guides/Blender%20pipeline.md)). Switching formats would touch all of them, so it needs evidence first.

Proposed comparison (scratch place, owner present, labelled asymmetric witness):
1. Export the witness as FBX with the current props_lib settings.
2. Export as FBX with Roblox's documented settings (Z Forward, Y Up, FBX Unit Scale).
3. Export as .glb with Blender defaults.
4. Import all three with the same importer preset. Record size, orientation and pivot for each against truth.

If .glb arrives correctly sized and facing, the truth.json and yaw corrections become optional safety checks rather than mandatory fixes. Extra Model nesting would need the install scripts to search descendants.

## Failure checklist
- [ ] Switched formats without the witness test.
- [ ] Install scripts that assume MeshParts are direct children of the import Model.
- [ ] glTF exported with "+Y Up" off.
- [ ] Mixed formats within one job, so scripts handle two hierarchies.

## Sources
- [official] Roblox, Blender, https://create.roblox.com/docs/art/blender. Read: FBX scale options and the glTF statement.
- [official] Roblox, Importer, https://create.roblox.com/docs/studio/importer. Read: what FBX and glTF create, `_Node` suffix.
- [official] Roblox, 3D Export, https://create.roblox.com/docs/art/modeling/gltf-export. Read in full: beta, supported data, permissions.
- [official] Blender manual, glTF 2.0 add-on, https://docs.blender.org/manual/en/latest/addons/import_export/scene_gltf2.html. Read the bundled copy: the "Y Up" export option (glTF convention, +Y up) and +Y-up tangent normal maps. The metres/Y-up definition of glTF itself is background knowledge of the Khronos spec, not re-read here.
- [official] Blender API, bpy.ops.export_scene.fbx, https://docs.blender.org/api/current/bpy.ops.export_scene.html. Read the bundled copy: apply_scale_options values.

## Evidence limits
glTF has not been tested in SMASH. The claim that it avoids scaling steps is Roblox's; the yaw behaviour is unknown.

## Next exercise
Run the three-way comparison above and add its results to [Axis and yaw test matrix](14%20Axis%20and%20yaw%20test%20matrix.md).

Related: [Track O index](INDEX.md) · [FBX export settings reconciled](13%20FBX%20export%20settings%20reconciled.md) · [Studio 3D Importer settings](10%20Studio%203D%20Importer%20settings.md) · [Import and orientation sanity checks](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/32%20Import%20and%20orientation%20sanity%20checks.md)
