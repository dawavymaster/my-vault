---
title: "glTF and OBJ export alternatives"
tags: [tools, blender, gltf, export, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# glTF and OBJ export alternatives

## Purpose
FBX is the proven SMASH route. This note records when glTF (`.glb`) or OBJ is the better choice and how to export them from a script, so a helper doesn't switch formats by accident or out of habit.

## Mechanism
- **glTF:** `bpy.ops.export_scene.gltf(filepath, export_format=..., use_selection=..., export_apply=..., export_yup=True, export_animations=...)`.
  - `export_format` is GLB (one binary file) or GLTF_SEPARATE.
  - `export_yup=True` (the default) converts to a Y-up file.
  - `export_apply` applies modifiers.
  - Materials export as PBR metallic-roughness with embedded textures in GLB.
  - Read the current enum values with `bpy.types.EXPORT_SCENE_OT_gltf.bl_rna.properties["export_format"].enum_items` rather than hard-coding them. The bundled docs show an empty default for `export_format`, so its values vary by version.
- **OBJ:** `bpy.ops.wm.obj_export(...)` (the newer C++ exporter in `wm`). Geometry plus MTL materials only: no hierarchy names beyond objects, no smoothing groups unless enabled.
- **Roblox accepts** FBX, glTF and GLB, OBJ, and rbxm or rbxmx through the 3D Importer and the Assets API. The Assets API documents fbx, gltf, glb, rbxm and rbxmx for Model uploads, which arrive as packages.

## When to use which
| Format | Use for SMASH when | Avoid when |
| --- | --- | --- |
| FBX | rigid skin pieces and map kits (the proven installers expect FBX names and sizes) | always the default |
| GLB | PBR props whose textures you want embedded in one file (SurfaceAppearance-ready), or an Assets API Model upload from CI | when installers depend on FBX-specific import quirks |
| OBJ | a quick static geometry check, or a third-party tool that reads only OBJ | anything that needs names, hierarchy or smoothing preserved |

## Recipe: GLB export with version-safe enums
```python
import bpy
props = bpy.types.EXPORT_SCENE_OT_gltf.bl_rna.properties
fmt = "GLB" if "GLB" in [i.identifier for i in props["export_format"].enum_items] else props["export_format"].enum_items[0].identifier
bpy.ops.export_scene.gltf(filepath=r"C:\work\prop.glb", export_format=fmt, use_selection=True, export_apply=True)
```

## Applying it to SMASH
- **Don't switch an existing pipeline's format** without re-proving the import maths: scale, axis and the 180° yaw ([45](45%20FBX%20export%20recipe%20for%20Roblox.md)). The yaw quirk is documented for FBX imports and may differ for GLB.
- **For SurfaceAppearance props,** bake to one material first. One material per mesh is the Roblox rule. The `bake_to_single_material` extension needs Blender 5.1 ([61](61%20Blender%20extensions%20candidates%20with%20version%20gates.md)).

## Failure checklist
- Assuming GLB imports with the same yaw and scale as FBX.
- Multiple materials per mesh, where Roblox supports one.
- Hard-coded enum strings that changed between versions.
- OBJ losing the names installers need.

## Sources
- Bundled Blender API docs: the `bpy.ops.export_scene.gltf` signature (parameters `export_format`, `use_selection`, `export_apply`, `export_yup`, `export_animations`) and `bpy.ops.wm` (obj_export), grepped 2026-10-25.
- [Assets usage guide](https://create.roblox.com/docs/cloud/guides/usage-assets): supported Model formats.
- [Texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications): one material per mesh.
- The Blender MCP instruction: read enums rather than hard-coding them.

## Evidence limits
Not run. GLB import behaviour in Studio wasn't tested in this project.

## Next exercise
Export the same notched test box as FBX and as GLB. Import both into Studio and compare scale, axis and yaw, then record the result in [45](45%20FBX%20export%20recipe%20for%20Roblox.md).

Related: [Track P index](INDEX.md) · [45 FBX](45%20FBX%20export%20recipe%20for%20Roblox.md) · [50 drift gate](50%20Blender%20version%20and%20API%20drift%20gate.md) · [35 Assets API](35%20Assets%20API%20upload%20recipe.md)
