> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: a whole furniture set from Blender in one import

Back to [[Drive Import Home]] · see [[lesson_blender_to_studio_import]] · [[lesson_parts_vs_blender]] · hsp_lobby (not imported)

- **Why:** the user said the parts-built desk "looks like just shapes", the stove "looks bad", and wanted the interior "detailed, not good". Part-built furniture can't get bevels, curved legs, drawer panels, glass and so on. Blender can.
- **Built (Blender helpers in text block `int_h`, file `<project folder>\cabin_interior.blend/.fbx`):** WoodStove (cast iron, curved legs, glowing door window, burner lids, kettle, stovepipe with joints + damper, stone hearth, brick heat shield, log rack), Desk (2 pedestals × 3 panelled drawers with brass pulls, blotter, open logbook, banker's lamp, typewriter, mug, pen cup), DeskChair (swivel captain's chair), Table (turned pedestal, hurricane lantern, enamel mugs, map, compass), Chair ×2 (ladder-back, rush seat), Cot (log frame, ticking mattress, striped blanket), Footlocker, Bookshelf (random books with gold bands), RockingChair, SupplyShelf (jars, flashlights, boxes, canteens, rope, first aid). 109 meshes, 84k tris, max 18.4k.
- **Pipeline that worked:**
  1. Every object is named `Piece__Material`. Join by piece+material on export, so the import gives one MeshPart per piece+material.
  2. **Markers**: per piece, a tiny cube at the floor origin (`Piece__Marker`) and one 2 studs in front (`Piece__MarkerF`). In Studio: `T = lookAt(target, target+fwd) * lookAt(o, o+f):Inverse()`, apply to every part, delete the markers. Placement and facing are then exact, without guessing the FBX axis swap.
  3. Colors/materials come from a palette keyed by the material name in the part name (`name:match("^(.-)__(%a+)")`, which strips Blender's `.001`). Colors ×0.85. Fire → Neon + PointLight, Glass → Transparency 0.5. Collision only on bigger parts.
  4. One computer-use import (Ctrl+M → type the path → Import).
- **Gotchas:** the brick heat shield sat inside the log wall. Logs bulge about 0.5 past the wall plane, so stand wall-backed pieces ~0.5 off it. Check what a big piece covers (the shelf covered the window) and screenshot each corner.
- The user's taste: **really detailed** interiors. Blender for furniture, parts only for tiny extras.

## Brain links
Skills: [[skill_modeling_blender]] · [[skill_interior_design]]
Related: [[g_duvall_house_production]] · [[f_modular_kit_trim_sheets]] · [[d_rigid_accessory_pipeline]] · [[e_mesh_import_fidelity_lod]] · [[f_indoor_light_props]] · [[e_material_variants_physical_props]]
Linked from: [[lesson_lift_rebuild]] · [[lesson_upgrade_scripted_models]] · [[o_blocky_prop_proportions]] · [[o_bpy_primitive_composition]]
