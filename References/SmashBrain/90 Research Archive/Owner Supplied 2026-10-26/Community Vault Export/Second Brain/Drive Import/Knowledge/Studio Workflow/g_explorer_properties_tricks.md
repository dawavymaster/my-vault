> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-studio-workflow
source: "Google Drive folder 'aihivemind' (brain/studio_workflow), imported 2026-10-23, scrubbed"
---
# Explorer and Properties Power Tips
Skills: [[skill_studio_workflow]] (+ [[skill_building_parts]])
Source: `roblox-docs/studio/explorer`, `studio/properties`, `studio/align-tool`, `studio/pivot-tools`, `studio/collision-groups-editor`, `studio/material-manager`
- Explorer search: type names, or `classname:AudioPlayer`; buttons select all matches; shift-click works on filtered lists. Drag onto a parent to reparent.
- Properties filter box (Ctrl+Shift+P) finds props fast; long values expand per axis (Size X/Y/Z). Color fields: swatch picker or type "255, 0, 40".
- Attributes (+ Add Attribute, gear to rename/delete) store config like TopSpeed=175; Tags for CollectionService.
- Script.RunContext: Legacy / Server / Client lets a Script run anywhere (e.g. client code in Workspace).
- Sequence editors: ColorSequence and NumberSequence keypoints (Start/End + middle), NumberSequence envelope adds random spread.
- Align tool: Min/Center/Max per axis, relative to selection bounds or active object, world or local.
- Pivot tools: Edit Pivot, snap to hotspots (corners/centers), Reset; Model.PrimaryPart sets default pivot.
- Collision Groups Editor: table/list views, add selected parts to group, untick pairs that should not collide (e.g. Doors vs Players).
- Material Manager: create MaterialVariant from base, Set as Override to replace a material globally; Physics props (Density, Elasticity, Friction, weights).
Related: [[lesson_folders_vs_models]] · [[lesson_parts_vs_blender]] · [[g_collab_drafts_packages]]
Used in: [[lesson_blender_to_studio_import]] · [[lesson_cut_wall_openings]] · [[lesson_match_log_rows]] · [[lesson_roblox_blender_plugin]] · roblox_studio_setup (not imported)
Linked from: [[g_physics_props_constraints]] · [[m_studio_plugin_building]] · [[n_tool_library_catalog_by_job]]
