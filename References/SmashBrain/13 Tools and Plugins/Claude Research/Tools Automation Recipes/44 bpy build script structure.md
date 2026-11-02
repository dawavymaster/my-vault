---
title: "bpy build script structure"
tags: [tools, blender, bpy, build, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# bpy build script structure

## Purpose
A model should be produced by a script that can be re-run from nothing, not by hand edits that can't be repeated. Then the owner's corrections ("model more of the suit as real 3D parts", "too simple") become parameter changes followed by a rebuild, and every rebuild produces the same exports, manifest and review renders.

## Mechanism (the Skins327 pattern, `Blender/Skins327/_lib/kit.py`, 426 lines)
1. **Reset:** start from an empty scene (`reset()`). Don't build on whatever the last run left behind.
2. **Shared helpers,** proven in the kit:
   - `srgb()` colour conversion, because Roblox colours are sRGB 0-255 and Blender's shader inputs are linear;
   - `material(key)`;
   - geometry builders: `shell`, `band`, `rounded_box`, `disc`, `sweep`, `cone`, `cape_sheet`, `mantle`, `chest_shell`, `relief`, `plate_on`, `solidify`;
   - `fix_normals`, `apply_mods`, `mirror_x`, `join`.
3. **Per-skin `src/build.py`:** imports the kit and calls the builders with skin-specific numbers. All taste lives here.
4. **Registration:** `add(ob, bone, key, cape, desc)` records each piece with its R6 bone (Head, Torso, Right Arm and so on), material key and description.
5. **`finish()`:**
   - for each piece, decimate over budget (cap about 9,500 triangles per piece, below the 10k import limit);
   - smooth-shade every face;
   - **recentre the mesh on its bounding-box centre** and place it at bone centre plus offset;
   - write `manifest.json` (see [49](49%20Manifests%20and%20truth%20files%20from%20Blender.md));
   - export the FBX ([45](45%20FBX%20export%20recipe%20for%20Roblox.md));
   - save the `.blend`;
   - print `S327 BUILD OK` with triangle counts.
6. **Round-trip check** (`check_import.py`): import the FBX into an empty scene and compare names, sizes, triangles and smoothing with the manifest. The pass condition is no missing or extra pieces, size error under 0.001, all faces smooth and at most 10,000 triangles.

## Rules distilled
- **Look shader nodes up by type**, never by name: `next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")`. Node names are localised (Blender MCP server guidance).
- **Put material colours on the shader node inputs.** `material.diffuse_color` only affects the viewport.
- **Never hardcode enum identifiers that changed between versions.** Read them from `bl_rna` (see [50](50%20Blender%20version%20and%20API%20drift%20gate.md)).
- **Build with the data API** (bmesh, `from_pydata`) for precise geometry. Operators depend on mode, selection and active object, and fail silently when those are wrong.
- **Leave no hidden state:** select explicitly before operators that act on the selection.
- **Respect the owner's Blender rule:** shade smooth on curved surfaces, use 24 or more segments on round shapes, keep crisp edges only where real hard edges exist, and export with `mesh_smooth_type='FACE'`.

## Skeleton
```python
import bpy, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "_lib"))
import kit  # reset, builders, add, finish
kit.reset()
chest = kit.chest_shell("GL_Chest", "suit_black")
kit.add(chest, "Torso", "suit_black", False, "armoured chest plate")
emblem = kit.disc("GL_Emblem", "lantern_green", center=(0, 0.52, 3.3), normal=(0, 1, 0), r=0.32, t=0.03)
kit.add(emblem, "Torso", "lantern_green", False, "lantern crest")
kit.finish(ROOT, "GreenLanternBatmanSkins327", "GreenLanternBatman327", "Batman", BODY)
```
(The argument names are illustrative. Read `kit.py`'s real signatures before calling.)

## Applying it to SMASH
- **New skins:** copy the Skins327 folder layout (`src/build.py`, `tex/`, `out/`, `renders/`) and reuse `_lib` instead of starting over.
- **Hair is never modelled** (owner rule). Builds leave hair to catalog accessories.
- **Maps:** the same pattern applies to arena kits (a truth file instead of a skin manifest), as in the Metro186 importer.

## Failure checklist
- Building on top of a previous run's scene.
- Finding nodes by localised name.
- Viewport colour only.
- Pieces over the 10k-triangle limit.
- Origins not centred, which breaks the size and offset maths in Studio.
- Running operators without setting the selection.
- Modelling hair.

## Sources
- `Blender/Skins327/_lib/kit.py` (function list and the full `finish()` read), `check_import.py` and `render.py` (read in full), 2026-10-25.
- Blender MCP server instructions (this session): shader lookup by type, enum reading, material colour inputs, the data API versus operators.
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): the Blender smoothing and segment rule, and the hair rule.

## Evidence limits
The kit's outputs exist from earlier sessions. This track didn't re-run any build.

## Next exercise
Re-run one existing skin build headlessly ([43](43%20Blender%20headless%20invocation%20recipe.md)) and `check_import.py`. Confirm `IMPORT CHECK True` and record the run's Blender version.

Related: [Track P index](INDEX.md) · [45 FBX export](45%20FBX%20export%20recipe%20for%20Roblox.md) · [49 manifests](49%20Manifests%20and%20truth%20files%20from%20Blender.md) · [Blender pipeline](../../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md)
