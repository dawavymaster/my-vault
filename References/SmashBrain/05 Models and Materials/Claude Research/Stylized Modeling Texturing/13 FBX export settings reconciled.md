---
title: FBX export settings reconciled
tags: [research, claude-campaign, track-o, blender, fbx, export, pipeline]
date: 2026-10-25
---
# FBX export settings reconciled

## Purpose
Three sources tell SMASH how to export FBX, and they disagree. This note lays them side by side, explains each option, and proposes one canonical setting set to test.

## Mechanism
**What each option does** (Blender FBX exporter, bpy names in brackets):
- **Path Mode = Copy + Embed Textures** (`path_mode='COPY'`, `embed_textures=True`): copies images and packs them into the FBX so Studio can upload them.
- **Apply Scalings** (`apply_scale_options`): `FBX_SCALE_NONE` ("All Local") applies custom and unit scaling into object transforms and leaves the FBX scale at 1; `FBX_SCALE_UNITS` ("FBX Units Scale") applies custom scaling to objects and writes unit scaling into the FBX header. Studio, like Blender, may read that header to decide units.
- **Apply Unit** (`apply_unit_scale`): take scene unit settings into account.
- **Forward / Up** (`axis_forward`, `axis_up`): axis conversion. Blender is Y forward, Z up. The Blender manual says Y-up applications commonly need -Z Forward, Y Up. Roblox's Blender page says Z Forward, Y Up. These differ by a 180° turn about the vertical axis.
- **Apply Transform** (`bake_space_transform`): bakes the axis conversion into vertex data instead of object rotation. Marked experimental and known broken with armatures and animation.
- **Smoothing** (`mesh_smooth_type`): `OFF` ("Normals Only") writes custom split normals only; `FACE` writes per-face smoothing flags; `EDGE` writes edge sharpness; `SMOOTH_GROUP` writes groups. The manual says Normals Only is generally most accurate if the importer supports custom normals.
- **Apply Modifiers** (`use_mesh_modifiers`): exports the evaluated mesh.
- **Add Leaf Bones** (`add_leaf_bones`): off for Roblox (rig exports).
- **Bake Animation** (`bake_anim`): off unless exporting keyframes.

**The three sources compared**
| Option | Roblox docs | Vault Blender pipeline note | `props_lib.export()` in code |
|---|---|---|---|
| Path / embed | Copy, embed | Copy, embed | not set (defaults: Auto, no embed) |
| Apply Scalings | FBX Unit Scale | not stated | default (All Local) |
| Forward / Up | Z / Y | -Z / Y | -Z / Y |
| Smoothing | not stated | `FACE` (owner rule 2026-10-11) | `OFF` (Normals Only) |
| Apply Transform | not stated | not stated | `True` (experimental) |
| Leaf bones / anim | off / off unless animated | not stated | leaf off; anim default on |

So the shared library exports without embedded textures, with Normals Only smoothing and an experimental space-transform bake, while the written rule says embedded textures and Face smoothing. Missing embedding may be deliberate where textures are uploaded separately through `strip_tex.py`, but nothing says so.

**What the job scripts actually do** (grep of 169 `export_scene.fbx` calls under `Blender/`, 2026-10-25): forward `-Z` in all 158 calls that set it; `mesh_smooth_type='FACE'` in 147, `'OFF'` in 3; `embed_textures=True` in 101, `False` in 20; `bake_space_transform=True` in 82, `False` in 14; `apply_scale_options` left at default in most, `FBX_SCALE_NONE` written in 15, `FBX_SCALE_UNITS` in 3, `FBX_SCALE_ALL` in 1. The team's real convention is therefore -Z forward, Face smoothing, mostly embedded, and a mix of space-transform settings. That mix is a likely source of inconsistent yaw between jobs.

## Application to Smash Universe
Proposed canonical settings, to be confirmed by the witness test in [Axis and yaw test matrix](14%20Axis%20and%20yaw%20test%20matrix.md):

```python
bpy.ops.export_scene.fbx(
    filepath=path, use_selection=True, object_types={'MESH'},
    apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS', global_scale=1.0,
    axis_forward='-Z', axis_up='Y',      # current project choice; test 'Z' too
    bake_space_transform=False,          # test True vs False on the witness
    mesh_smooth_type='FACE',             # owner rule; test 'OFF' for custom normals
    use_mesh_modifiers=True, use_triangles=False,
    add_leaf_bones=False, bake_anim=False,
    path_mode='COPY', embed_textures=True)
```

Don't change `props_lib.py` without that test: every existing installer assumes the current yaw and scale. Record the decision in [Blender pipeline](../../Production%20Guides/Blender%20pipeline.md) once tested.

## Failure checklist
- [ ] Exported with library defaults and assumed textures were embedded.
- [ ] Changed forward axis in one job only, so its installer needs a different yaw.
- [ ] `bake_space_transform=True` on a rigged export.
- [ ] Smoothing type changed without checking faceting on a curved prop in Studio.
- [ ] Bake Animation left on for a static prop (adds a take).

## Sources
- [official] Roblox, Blender, https://create.roblox.com/docs/art/blender, and Export requirements, https://create.roblox.com/docs/art/modeling/export-requirements. Read in full via fetch.
- [official] Blender manual, FBX add-on, https://docs.blender.org/manual/en/latest/addons/import_export/scene_fbx.html. Read the bundled copy: smoothing options, axis note, Apply Transform.
- [official] Blender API, export_scene.fbx, https://docs.blender.org/api/current/bpy.ops.export_scene.html. Read the bundled copy: parameter values and warnings.
- [vault] 05 Models and Materials/Production Guides/Blender pipeline.md and Blender/props_lib.py `export()` (lines 462 to 483). Read.

## Evidence limits
No export was run for this note (Blender was off-limits for this track). The bundled manual may be newer than the owner's Blender 4.4.3, though these options have been stable.

## Next exercise
Run the witness matrix and then align either the pipeline note or `props_lib.export()` so they match.

Related: [Track O index](INDEX.md) · [Axis and yaw test matrix](14%20Axis%20and%20yaw%20test%20matrix.md) · [Smoothing and custom normals through import](17%20Smoothing%20and%20custom%20normals%20through%20import.md) · [Export checklist](72%20Export%20checklist.md)
