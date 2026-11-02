> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: Blender → Roblox Studio import

Back to [[Drive Import Home]] · see blender_setup (not imported) · [[lesson_blender_blocky_character]] · hsp_ranger_maple_model (not imported)

- **Roblox MCP can't import local files.** Studio's File → Import (Ctrl+M) needs computer use (screen control).
- **Computer use flow:** `computer_resolve_access ["Roblox Studio"]` → `computer_request_access` (user approves) → screenshot → File menu → **Import** → type the full path in the file box + Enter → Import Preview → **Import**. Call `computer_release_lock` when done.
  - Two Studio windows are open (lobby + forest). Click inside the right one, and check the window title says "lobby".
  - Menu bar is tiny: "File" sits at about x 13. I hit "Edit" first by mistake.
- **Import results:** Model `ranger_maple` in Workspace, one MeshPart per FBX object (`Maple_<Material>`), **all gray** (colors not kept). Uploaded to Roblox under the user's account. 1 Blender unit came in as 1 stud (6.14 tall).
- **After import (one execute_luau):** set colors by mesh name from the palette, SmoothPlastic (Metal for gold), anchor, no collide/query/touch. Find the facing from the Iris mesh offset and rotate. Put the feet on the old spot.
- **Colors:** Blender palette colors look too bright/yellow in Studio. About 0.75× brightness for shirt/hat/pants/skin.
- **Swapping an NPC:** keep the old rig invisible (Transparency 1, original value saved in attribute `OrigTransparency`, SurfaceGuis off). The Talk prompt, name sign and collision keep working. Switch back by restoring the attribute.

## Brain links
Skills: [[skill_modeling_blender]] · [[skill_studio_workflow]]
Related: [[e_blender_fbx_export_roblox]] · [[e_mesh_import_fidelity_lod]] · [[f_import_collision_materials]] · [[g_explorer_properties_tricks]] · [[d_layered_clothing_pipeline]] · [[h_publishing_flow_reach]]
Linked from: [[d_rigid_accessory_pipeline]] · [[e_surface_appearance_pbr_maps]] · [[g_layered_clothing_creature_pipeline]] · [[lesson_blender_furniture_set]] · [[lesson_open_cloud_upload]] · [[lesson_roblox_blender_plugin]] · [[o_bpy_materials_and_roblox_export]]
