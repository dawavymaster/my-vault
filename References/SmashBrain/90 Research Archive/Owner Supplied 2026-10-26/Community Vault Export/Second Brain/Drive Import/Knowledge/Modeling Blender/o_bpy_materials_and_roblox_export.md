> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-modeling-blender
source: "Google Drive folder 'aihivemind' (brain/modeling_blender), imported 2026-10-23, scrubbed"
---
# bpy Materials, Poly Haven Textures and Roblox Export
Skills: [[skill_modeling_blender]] (+ [[skill_studio_workflow]])
Source: HF `LiM-De/blenderllm-v2-polyhaven-dataset` (8 rows), `ilabai/3dcodeverse` shaders, `FreedomIntelligence/BlendNet` colors
- Flat color material (blocky style; also shows in viewport and exports as FBX color):
```
def mat(name, rgb, rough=0.8):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough
    m.diffuse_color = (*rgb, 1); return m
```
- Blender colors are linear. Hex -> linear: `c=v/255; c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4`. Skipping this makes colors look washed out.
- Reuse materials by name: `bpy.data.materials.get(name) or mat(...)` to avoid Wood.001 copies.
- Poly Haven PBR pattern: image node for *diff* -> Base Color; *nor* image with colorspace 'Non-Color' -> Normal Map node -> Normal; rough map also Non-Color. Same maps feed a Roblox SurfaceAppearance.
- Append assets from a .blend: `with bpy.data.libraries.load(path, link=False) as (src, dst): dst.objects = src.objects`, then link each to `bpy.context.collection`.
- HDRI preview lighting: World nodes Environment Texture -> Background; only for renders/thumbnails, not exported.
- Before export: apply all transforms, apply modifiers, recalc normals (`bpy.ops.mesh.normals_make_consistent(inside=False)` in edit mode), origin to bottom center.
- Tri count check: `sum(len(p.vertices)-2 for p in o.data.polygons)`; keep each MeshPart well under the Roblox per-mesh limit (about 20k tris); props aim 200-2k.
- Export selected as FBX: `bpy.ops.export_scene.fbx(filepath=p, use_selection=True, object_types={'MESH'}, use_mesh_modifiers=True, apply_scale_options='FBX_SCALE_UNITS', axis_forward='-Z', axis_up='Y')`. OBJ alt: `bpy.ops.wm.obj_export(filepath=p, export_selected_objects=True)`.
- One object = one MeshPart on import; one material slot per object is simplest (Roblox takes one texture/color per MeshPart).
Related: [[e_blender_fbx_export_roblox]] · [[e_surface_appearance_pbr_maps]] · [[lesson_blender_to_studio_import]] · [[o_bpy_primitive_composition]]
