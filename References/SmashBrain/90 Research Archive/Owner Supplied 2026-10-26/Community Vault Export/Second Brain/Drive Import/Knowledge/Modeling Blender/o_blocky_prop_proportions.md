> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-modeling-blender
source: "Google Drive folder 'aihivemind' (brain/modeling_blender), imported 2026-10-23, scrubbed"
---
# Blocky Low-Poly Prop Proportions (in studs)
Skills: [[skill_modeling_blender]] (+ [[skill_building_parts]], [[skill_interior_design]], [[skill_map_building]])
Source: proportions seen in HF `FreedomIntelligence/BlendNet` furniture/props (table, sofa, ottoman, shelf, panel), scaled to a Roblox avatar
- Scale anchor: R15 avatar is about 5-5.5 studs tall, 1 stud ~ 0.28 m. Build in Blender at 1 unit = 1 stud and check with a 1x1x1 test cube after import.
- Door 4 W x 7.5 H x 0.4 D; wall 1 thick, 12-14 tall per floor; window sill 3 high, window 3x3.
- Chair: seat 2.5x2.5 at height 1.8-2, back 3 tall above seat. Table: top 0.3 thick at 3-3.5 height, legs 0.4 square inset 0.2.
- Sofa (BlendNet layout): base W x 3 x 1.5, backrest W x 0.6 x 2.5 at back, armrests 0.6 wide x 2.2 tall at both ends (use Mirror).
- Bed 5 W x 8 L, mattress top at 2. Shelf/bookcase 4 W x 1.2 D x 7 H, boards 0.2 thick, 4-5 levels (Array).
- Crate 3x3x3 with 0.2 bevel; barrel cylinder r1.3 h3.5, 10-12 sides, 2 torus or thin cylinder hoops.
- Car: body 7 W x 14 L x 3 H, cabin 6 x 7 x 2.5 set back, wheels r1.3 width 1, 12 sides, ground clearance 0.6. Model half + Mirror.
- Cabin/ranger station (HSP): footprint 24x20, walls 12 tall, gable roof overhang 1.5, porch 1 high with 3 steps of 0.33.
- Blocky style rules: few big shapes, 1-segment bevels, flat colors per part, 8-12 sided cylinders, slightly chunky (exaggerate thickness 1.2-1.5x vs real).
- Silhouette first: block main volume, then 2-3 detail layers max (trim, handles, bolts) so it reads at game distance.
- Keep pivot at bottom-center for props, hinge edge for doors, wheel center for wheels.
Related: [[o_bpy_primitive_composition]] · [[o_bpy_modifier_recipes]] · [[lesson_blender_furniture_set]] · [[lesson_flat_detail_layers]] · hsp_lobby (not imported)
