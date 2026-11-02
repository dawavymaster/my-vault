> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: cut openings in log walls + find unnamed props

Back to [[Drive Import Home]] · see [[lesson_window_needs_hole]] · hsp_lobby (not imported)

- **Task:** make the 3 cabin windows (side, back, side) see-through, delete the flower boxes, delete 2 "random wood blocks".
- **Generic wall cut (works for any wall):** `GetPartBoundsInBox(glass.CFrame, (opening w, opening h, 3 deep))` with Include = Station. For each `Log`/`Chink` part: find its **long axis** (the biggest size component → `XVector`/`YVector`/`ZVector`), project the glass center onto it (`t0`), then clone two pieces `[-L/2, t0-w]` and `[t0+w, L/2]`, resize along that axis, and delete the original. 4 logs per window.
- **Finding props when names are unknown:** search by **shape + size + height** (cylinders 1.2–4 studs wide near the ground) across the whole workspace, excluding known groups (OilDrums). That found `Station.Stump` and `Station.RainBarrel` in one call.
- `Shape` only exists on `Part`, not `MeshPart`. Check `d:IsA("Part")` before reading it.
- **Screenshot tip:** `screen_capture` with a camera far outside the cabin aimed the wrong way. Aim close to the target, and double-check which axis the wall faces first.

## Brain links
Skills: [[skill_building_parts]] · [[skill_interior_design]]
Related: [[e_solid_modeling_csg]] · [[g_explorer_properties_tricks]] · [[g_duvall_house_production]] · [[f_modular_kit_trim_sheets]] · [[f_import_collision_materials]] · [[e_cframe_positioning_patterns]]
Linked from: [[f_constraints_doors_elevators]] · [[lesson_wall_backing_and_live_edits]] · [[o_bpy_modifier_recipes]]
