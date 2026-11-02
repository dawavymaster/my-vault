---
title: Batch export with manifest
tags: [research, claude-campaign, track-o, blender, python, export, manifest]
date: 2026-10-25
---
# Batch export with manifest

## Purpose
Export many assets consistently in one run, each with a manifest that the Studio install step can trust (sizes, pivots, materials, budgets), instead of hand-exporting and fixing sizes after import.

## Mechanism
The project's pipeline already ships manifests (object, size, tris, intended Roblox material), a `truth.json` of true centres and sizes in Roblox axes (`fbx_truth.py`), material tables (`mats.py`), and merge/split tools for import batching ([Blender pipeline](../../Production%20Guides/Blender%20pipeline.md)). The Skins327 manifest adds per-piece R6 bone, offset CFrame relative to the bone centre, colour, material and cape flag.

Blender's FBX exporter can batch by collection (`batch_mode`), but the project merges files deliberately (`merge_fbx.py`) to reduce import sessions. A script that loops over collections, exports each with the canonical settings, and writes one combined manifest keeps both options.

Axis mapping used by the pipeline: Blender X = Roblox X, Blender Y = -Roblox Z, Blender Z = Roblox Y.

## Application to Smash Universe
Draft (untested):

```python
import bpy, json, os

def to_roblox(v):            # Blender (x, y, z) -> Roblox (x, y, z) per pipeline note
    return [round(v[0], 4), round(v[2], 4), round(-v[1], 4)]

def export_collection(coll, out_dir, settings):
    bpy.ops.object.select_all(action='DESELECT')
    objs = [o for o in coll.all_objects if o.type == 'MESH']
    for o in objs: o.select_set(True)
    path = os.path.join(out_dir, coll.name + ".fbx")
    bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={'MESH'}, **settings)
    entries = []
    for o in objs:
        size = [o.dimensions.x, o.dimensions.z, o.dimensions.y]   # Roblox X, Y, Z
        entries.append({
            "name": o.name,
            "size": [round(s, 4) for s in size],
            "pivot_world": to_roblox(o.matrix_world.translation),
            "tris": sum(len(p.vertices) - 2 for p in o.data.polygons),
            "material": o.active_material.name if o.active_material else None,
            "roblox": o.get("roblox", {}),     # custom props: Material, CollisionFidelity, RenderFidelity, bone, offset
        })
    return path, entries

SETTINGS = dict(apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS', axis_forward='-Z', axis_up='Y',
                bake_space_transform=False, mesh_smooth_type='FACE', use_mesh_modifiers=True,
                add_leaf_bones=False, bake_anim=False, path_mode='COPY', embed_textures=True)
# SETTINGS must be replaced by the winner of the axis and yaw test matrix (note 14).

def export_all(root_coll_name, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    manifest = {"settings": SETTINGS, "assets": {}}
    for coll in bpy.data.collections[root_coll_name].children:
        path, entries = export_collection(coll, out_dir, SETTINGS)
        manifest["assets"][coll.name] = {"fbx": os.path.basename(path), "objects": entries}
    with open(os.path.join(out_dir, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)
```

Conventions:
- Store Roblox-side intent on each object as a custom property `roblox` (`{"Material": "Metal", "CollisionFidelity": "Hull", "RenderFidelity": "Precise", "bone": "Left Arm", "offset": [...]}`), so the installer sets them instead of guessing.
- Record export settings in the manifest; installers check they match the yaw they apply.
- Keep `fbx_truth.py` as the source of truth for sizes until the axis test proves imports arrive correct.

## Failure checklist
- [ ] Manifest sizes in Blender axes, read as Roblox axes.
- [ ] Settings differ between collections in one run.
- [ ] Manifest written before validation passed.
- [ ] Custom Roblox properties lost because the installer ignores them.
- [ ] Rotated objects measured with `dimensions` (which are local-axis); apply rotation first.

## Sources
- [vault] 05 Models and Materials/Production Guides/Blender pipeline.md (axes mapping, manifests, tools); Blender/Skins327/CONTRACT.md (manifest fields). Read.
- [official] Blender API, export_scene.fbx parameters including batch_mode (bundled). Read.

## Evidence limits
Untested. `o.dimensions` reflects object-local axes; correct only with applied rotation (the validation script checks that).

## Next exercise
Run the exporter on a two-collection test scene and diff its manifest sizes against `fbx_truth.py` output for the same objects.

Related: [Track O index](INDEX.md) · [Automated asset validation script](69%20Automated%20asset%20validation%20script.md) · [FBX export settings reconciled](13%20FBX%20export%20settings%20reconciled.md) · [Reimport and stable mesh names](11%20Reimport%20and%20stable%20mesh%20names.md)
