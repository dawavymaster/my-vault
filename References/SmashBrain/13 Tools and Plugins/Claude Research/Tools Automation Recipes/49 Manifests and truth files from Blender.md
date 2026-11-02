---
title: "Manifests and truth files from Blender"
tags: [tools, blender, manifest, installer, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Manifests and truth files from Blender

## Purpose
The manifest connects Blender to Studio. It records every piece's name, bone, offset, true size, colour, material and triangle count in Roblox axes, so the installer can rebuild the asset exactly. The importer's scale and rotation then stop mattering. This note documents the format already in use and the conversions it depends on.

## Mechanism (from `kit.finish`)
Per skin, `out/manifest.json` contains:
- `skin`, `hero` and a long `note` that states the conventions inside the file itself;
- `body_colors` for the six R6 parts;
- `clothing` (shirt and pants paths);
- `pieces[]`, each with:
  - `name`;
  - `bone`: one of Head, Torso, Right Arm, Left Arm, Right Leg, Left Leg;
  - `offset_cframe = [x, z, -y]`: the Blender offset from bone centre converted to Roblox axes (+X right, +Y up, -Z front);
  - `offset_lua = "CFrame.new(x, z, -y)"`;
  - `size = [sx, sz, sy]`: the true `MeshPart.Size` to set after import;
  - `color_rgb`, `color_hex`;
  - `material` (Fabric for capes, otherwise SmoothPlastic unless mapped);
  - `cape` and its attribute `Cape133`;
  - `tris`;
  - `description`.
- `total_tris` and `max_piece_tris`.

How it is consumed:
- the builder ([18](18%20Generating%20installers%20from%20Python%20build%20scripts.md)) validates the manifest and embeds it;
- the installer welds each piece as `Bone.CFrame * offset` (the Bone133 and Offset133 attributes) and applies the per-skin YAW;
- `check_import.py` verifies that the FBX matches the manifest.

For maps, the equivalent is a **truth file** (`import/truth.json`, Metro186), served on :8193 and read by the Studio integrator. It records world CFrames, after which each MeshPart gets the 180° yaw correction.

## Axis conversion (the one formula to remember)
Blender is right-handed with Z up. Roblox is right-handed with Y up, and a character's front is -Z.

The kit's character convention puts the front along Blender +Y, so:
- Roblox **X** = Blender X;
- Roblox **Y** = Blender Z;
- Roblox **Z** = −(Blender Y).

```python
def to_roblox(v):  # mathutils.Vector in Blender space -> [x, y, z] Roblox
    return [round(v.x, 4), round(v.z, 4), round(-v.y, 4)]
def size_to_roblox(s):
    return [round(s.x, 4), round(s.z, 4), round(s.y, 4)]
```

## Recipe: minimal manifest writer for a new asset type
```python
import bpy, json
from mathutils import Vector
def bbox(ob):
    ws = [ob.matrix_world @ v.co for v in ob.data.vertices]
    lo = Vector(map(min, zip(*ws))); hi = Vector(map(max, zip(*ws)))
    return lo, hi
pieces = []
for ob in [o for o in bpy.context.scene.objects if o.type == "MESH" and o.name.startswith("ARENA_")]:
    lo, hi = bbox(ob); c = (lo + hi) / 2; s = hi - lo
    ob.data.calc_loop_triangles()
    pieces.append({"name": ob.name, "center": to_roblox(c), "size": size_to_roblox(s), "tris": len(ob.data.loop_triangles)})
json.dump({"units": "studs", "axes": "roblox", "pieces": pieces}, open(bpy.path.abspath("//out/truth.json"), "w"), indent=1)
```

## Applying it to SMASH
- Every Blender asset bound for Studio gets a manifest or truth file, and the installer reads only that. No hand-typed offsets in Luau.
- The manifest is the evidence for the "real 3D parts" request. `pieces[]` with descriptions and triangle counts shows what was modelled.
- Keep the self-describing `note` field. It has prevented axis mistakes across sessions.

## Failure checklist
- Storing Blender-axis numbers and converting in Luau. Convert once, in Python.
- Taking sizes from the imported MeshPart instead of the manifest (100× scale).
- Origins not centred before measuring.
- Forgetting the yaw correction for map pieces.
- Manifest names that differ from FBX object names.

## Sources
- `Blender/Skins327/_lib/kit.py` `finish()` (local, read in full).
- `Blender/Skins327/game/build_327s.py` (manifest validation).
- Project memory: the truth.json yaw correction and the :8193 server.
- [Importing into Studio](../../Production%20Guides/Importing%20into%20Studio.md).

## Evidence limits
The manifest format is proven by existing outputs. The minimal writer is untested. `map(min, zip(*ws))` relies on mathutils Vectors being iterable, which they are, but confirm on first run.

## Next exercise
Run the minimal writer on a two-cube scene and check that the centres convert as expected, for example a cube at Blender (1, 2, 3) gives Roblox [1, 3, -2].

Related: [Track P index](INDEX.md) · [44 build scripts](44%20bpy%20build%20script%20structure.md) · [45 FBX export](45%20FBX%20export%20recipe%20for%20Roblox.md) · [18 builder](18%20Generating%20installers%20from%20Python%20build%20scripts.md)
