> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (brain/building_parts), imported 2026-10-23, scrubbed"
---
# Modular Kits, Trim Sheets and Pivots
Skills: [[skill_building_parts]] (+ [[skill_modeling_blender]] [[skill_map_building]])
Source: `roblox-docs/tutorials/assembling-modular-environments`, `roblox-docs/tutorials/environmental-art-curriculum/Section2-3`
- Build a kit of pieces on a fixed grid (e.g. 5-stud wall widths): wall, corner, doorway, trim, cap, stairs.
- Set each piece's pivot at a corner/edge so it snaps cleanly; use Pivot tools + grid snap to align.
- Trim sheets: one texture strip holds many trims (ceiling, doorway, panels) - reuse across meshes, cheap memory.
- Tileable textures: avoid unique standout marks or the repeat becomes obvious.
- Wall mesh = Wall + Top_Trim + Bottom_Trim parts; swap SurfaceAppearance per part for variety.
- Keep SurfaceAppearances as PackageLinks (SA_Concrete_Trim_A etc.) so one edit updates every copy.
- Recolor variants: MeshPart Color + MaterialVariant (e.g. PaintedBrick) instead of new textures.
- Dress facades with props last: awnings, railings, fire escapes, plants break up repetition.
- Check prop scale against an avatar standing next to it.
- HSP: ranger-station walls/log trims as a small kit, one wood trim sheet.
Related: [[f_greybox_level_layout]] · [[f_import_collision_materials]] · [[lesson_flat_detail_layers]]
Used in: [[lesson_blender_furniture_set]] · [[lesson_cut_wall_openings]] · [[lesson_lift_rebuild]] · [[lesson_match_log_rows]] · [[lesson_mesh_clone_on_many]] · [[lesson_parts_vs_blender]] · [[lesson_pavement_rejected]] · [[lesson_trim_ring_overlap]] · [[lesson_upgrade_scripted_models]] · [[lesson_window_needs_hole]] · [[model_making]]
Linked from: [[i_procedural_models]]
