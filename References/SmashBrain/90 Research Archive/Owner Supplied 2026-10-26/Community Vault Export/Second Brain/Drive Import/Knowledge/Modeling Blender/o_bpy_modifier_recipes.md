> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-modeling-blender
source: "Google Drive folder 'aihivemind' (brain/modeling_blender), imported 2026-10-23, scrubbed"
---
# bpy Modifier Recipes (bevel, array, mirror, solidify, boolean)
Skills: [[skill_modeling_blender]] (+ [[skill_building_parts]])
Source: HF `ilabai/3dcodeverse` (solidify tank, remesh, subsurf), `FreedomIntelligence/BlendNet` (boolean bowl)
- Add with `m = o.modifiers.new("Name", 'TYPE')`, set fields, then apply. Apply scale first or bevel/solidify widths come out uneven.
- Bevel (soft blocky edges, Roblox style): `m=o.modifiers.new("B",'BEVEL'); m.width=0.05; m.segments=1; m.limit_method='ANGLE'`. 1 segment = chamfer, cheap and reads well.
- Array (fence posts, stairs, shelves): `m=o.modifiers.new("A",'ARRAY'); m.count=6; m.relative_offset_displace=(1.2,0,0)`. Stairs: add a 2nd array with offset (0,0,1) or use constant offset `m.use_relative_offset=False; m.use_constant_offset=True; m.constant_offset_displace=(0,1,0.5)`.
- Mirror (cars, chairs, buildings): model one half on +X, `m=o.modifiers.new("M",'MIRROR'); m.use_axis[0]=True; m.use_clip=True`.
- Solidify (hollow tank, cup, walls from a plane): `m=o.modifiers.new("S",'SOLIDIFY'); m.thickness=0.1; m.offset=-1` (grow inward).
- Boolean cut (bowl, window hole, door): `m=o.modifiers.new("C",'BOOLEAN'); m.operation='DIFFERENCE'; m.object=cutter; m.solver='EXACT'`, apply, then `bpy.data.objects.remove(cutter)`. Make cutter slightly bigger than the wall so faces do not overlap.
- Apply without context problems (good for MCP): `dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me`.
- Context apply alt: set active, `bpy.ops.object.modifier_apply(modifier=m.name)`.
- Voxel remesh (`'REMESH'`, mode='VOXEL', voxel_size) fuses messy joined parts, but makes many tris; use only for organic props, then Decimate.
- Decimate to hit tri budget: `m=o.modifiers.new("D",'DECIMATE'); m.ratio=0.5`. Triangulate (`'TRIANGULATE'`) before export so Roblox sees the same shading.
- Order matters: Mirror, then Array, then Boolean, then Bevel last (bevel the final cut edges).
Related: [[o_bpy_primitive_composition]] · [[e_solid_modeling_csg]] · [[lesson_cut_wall_openings]] · [[lesson_window_needs_hole]]
Linked from: [[o_3d_code_datasets_map]] · [[o_blocky_prop_proportions]]
