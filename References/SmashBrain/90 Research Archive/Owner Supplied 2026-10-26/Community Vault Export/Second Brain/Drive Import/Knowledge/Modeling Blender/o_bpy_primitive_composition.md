> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-modeling-blender
source: "Google Drive folder 'aihivemind' (brain/modeling_blender), imported 2026-10-23, scrubbed"
---
# bpy Primitive Composition (build props from boxes and cylinders)
Skills: [[skill_modeling_blender]] (+ [[skill_building_parts]])
Source: HF `FreedomIntelligence/BlendNet` (51 rows), `ilabai/3dcodeverse` (Infinigen-style factories)
- Every dataset script has the same flow: clear scene, make materials, add primitives in steps, name each part, assign material, join. Copy that flow.
- Gotcha seen in data: `primitive_cube_add(size=2)` + `scale=(a,b,c)` gives a box of 2a x 2b x 2c. Avoid confusion: use size=1 and set `scale` = real size, then apply scale.
- Gotcha: scripts often forget `import math`. Always import math, bmesh, mathutils at top.
- Box helper (size = full dims, z = bottom so objects sit on the floor):
```
def box(name, dx, dy, dz, x=0, y=0, z=0, mat=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + dz/2))
    o = bpy.context.active_object; o.name = name; o.scale = (dx, dy, dz)
    bpy.ops.object.transform_apply(scale=True)  # bevel/solidify need scale 1
    if mat: o.data.materials.append(mat)
    return o
```
- Corner-origin trick (3dcodeverse tank): add cube size 2 at (1,1,1), apply location, then scale by w/2,d/2,h/2: box spans 0..w, origin at a corner. Handy for walls and shelves.
- Radial parts (ports, legs, spokes): `for i in range(n): a = i*2*math.pi/n; add(..., location=(r*math.cos(a), r*math.sin(a), z), rotation=(0,0,a))`.
- Four legs: `for sx in (-1,1): for sy in (-1,1): box('Leg', t,t,h, sx*(W/2-t/2), sy*(D/2-t/2), 0)`.
- Join parts that share one material into one mesh (fewer MeshParts in Roblox): select all, set active, `bpy.ops.object.join()`. Keep moving parts (doors, wheels) separate.
- Low-poly cylinders: pass `vertices=8` or `12` (default 32 is wasteful for Roblox blocky style).
- Via Blender MCP, ops need a valid context; set `bpy.context.view_layer.objects.active = o` and `o.select_set(True)` before each op.
Related: [[o_bpy_modifier_recipes]] · [[o_blocky_prop_proportions]] · [[lesson_blender_furniture_set]] · [[lesson_parts_vs_blender]]
Linked from: [[o_3d_code_datasets_map]] · [[o_bpy_materials_and_roblox_export]]
