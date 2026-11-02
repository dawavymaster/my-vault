---
title: "FBX export recipe for Roblox"
tags: [tools, blender, fbx, export, roblox, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# FBX export recipe for Roblox

## Purpose
Export Blender meshes so they land in Studio with the right size, smoothing, names and facing, and record the known import quirks so the installer can correct them automatically.

## The proven call (from `kit.finish`)
```python
bpy.ops.object.select_all(action="DESELECT")
for ob in pieces: ob.select_set(True)
bpy.ops.export_scene.fbx(
    filepath=fbx_path,
    use_selection=True, object_types={"MESH"},
    mesh_smooth_type="FACE",          # owner rule: keep smoothing in the FBX
    use_mesh_modifiers=True,          # bake modifiers (bevels, mirror)
    axis_forward="-Z", axis_up="Y",   # Blender defaults made explicit
    apply_unit_scale=True, apply_scale_options="FBX_SCALE_NONE",
    bake_space_transform=False,
    add_leaf_bones=False,
)
```
The current operator signature (bundled API docs) still has these parameters, with defaults: `mesh_smooth_type='OFF'`, `add_leaf_bones=True`, `use_selection=False`, `bake_anim=True`. **The defaults are wrong for SMASH.** Always pass them explicitly.

## Known Studio import behaviour (project memory and installers)
- **Scale:** the 3D Importer brings Blender FBX in at about **100× scale**. Installers therefore set `MeshPart.Size` from the manifest's true sizes, not from what was imported.
- **Axes:** Blender Y maps to Roblox Z (a flight along -Y becomes the LookVector) and Blender Z maps to Roblox Y. The manifest stores offsets already converted: `(x, z, -y)`.
- **Mirroring:** the importer turns each mesh 180° about its own vertical axis. Map installers apply `CFrame * CFrame.Angles(0, math.pi, 0)` to every MeshPart. The 327s skins bake `YAW = 180` into the offsets ("importer turns meshes front-to-back, GL mask and OG Cap shield proved it").
- **Anchoring:** tick Anchored in the importer for props and maps.
- **No UVs:** meshes without UVs still show Roblox material textures (CrackedLava, Slate, Wood).
- **Triangle budget:** keep each piece under 10,000 triangles. The kit decimates anything over about 9,500.

## Recipe: export checklist
1. Apply or bake every transform you rely on. The kit recentres vertices and moves the object instead.
2. Name every object with the manifest name. Studio keeps names, and installers look pieces up by name.
3. Export only meshes, with `use_selection=True`.
4. Run the round-trip check (`check_import.py`). It must report `ok: true`.
5. Upload or import, then let the installer apply the manifest sizes, offsets and yaw.
6. Capture front, side and back in Studio ([10](10%20screen_capture%20verification%20loop.md)), and compare with the Blender renders ([47](47%20Blender%20orthographic%20comparison%20renders.md)).

## Applying it to SMASH
- **Never "fix" scale by scaling in Blender.** Keep true stud sizes in Blender (1 Blender unit = 1 stud) and let the manifest drive Studio.
- **If a piece faces backward in Play,** the installer's YAW is a one-line fix (the 327s design). Don't re-export rotated meshes.
- **Skinned or animated FBX** (rigs, R6 animation) follow different rules (track A and the animation evidence skill). This recipe is for rigid pieces.

## Failure checklist
- Default `mesh_smooth_type='OFF'`, which makes surfaces look faceted in Studio.
- Default `add_leaf_bones=True`, which adds junk bones on rigs.
- Exporting the whole scene, cameras and lights included.
- Trusting imported sizes.
- Forgetting the 180° importer yaw, so the model is mirrored.
- Over-budget pieces failing import.

## Sources
- `Blender/Skins327/_lib/kit.py`: the `finish()` export call, read 2026-10-25.
- Blender API `bpy.ops.export_scene.fbx` signature (bundled docs, `bpy.ops.export_scene.rst`).
- Project memory: importer scale, axes and the 180° yaw.
- `install_327s.luau` header: the YAW table and its comments.
- [Importing into Studio](../../Production%20Guides/Importing%20into%20Studio.md).

## Evidence limits
The bundled API docs may describe a newer Blender than 4.4 ([50](50%20Blender%20version%20and%20API%20drift%20gate.md)). The parameters used here are long-standing ones. Import quirks are as recorded by past sessions, not re-tested today.

## Next exercise
Export a 2×1×1 box with a known asymmetric notch. Import it in Studio and record the actual scale factor, axis mapping and yaw, then store the numbers in [F32 import sanity checks](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/32%20Import%20and%20orientation%20sanity%20checks.md).

Related: [Track P index](INDEX.md) · [44 build scripts](44%20bpy%20build%20script%20structure.md) · [49 manifests](49%20Manifests%20and%20truth%20files%20from%20Blender.md) · [F32 import checks](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/32%20Import%20and%20orientation%20sanity%20checks.md)
