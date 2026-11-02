> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: Roblox Blender add-on (upload without screen control)

Back to [[Drive Import Home]] · see blender_setup (not imported) · [[lesson_blender_to_studio_import]]

- Add-on: **roblox-blender-plugin v1.0.5** (made for Blender 3.2, installs + enables on 5.2). Ops: `rbx.oauth2login`, `rbx.install_dependencies`, `rbx.upload`. State in `bpy.context.window_manager.rbx` (`is_logged_in`, `is_finished_installing_dependencies`, `creator`, `creators`, `upload_statuses`).
- The user installed dependencies + logged in themselves (creator **zeta**, id <creatorId>). I didn't download or log in for them.
- **Sidebar:** `space.show_region_ui = True` opens the N panel. You can't pick its tab by code (`active_panel_category` is read-only), so tell the user to click the Roblox tab.
- **Upload from code doesn't work (yet):** its selection helper reads selections from OUTLINER/VIEW_3D areas *other than the current area*, so run it with `temp_override(area=PROPERTIES)`. Then `get_issues_blocking_upload` is empty and the selection is found, but `get_can_upload` is still False and poll fails. Didn't find out why.
- An **Empty** parent is not uploadable. Select mesh objects.
- `bpy.data.libraries.load` (append) brings objects in **without** reopening the file, so the add-on's login state survives. Opening a .blend could reset it.
- **Fallbacks:** user clicks Upload (1 click per batch), Open Cloud API key read from a file on the user's PC (never in chat), or computer-use import.

## Brain links
Skills: [[skill_modeling_blender]] · [[skill_studio_workflow]]
Related: [[g_terrain_editor_tools]] · [[g_script_debugger_tools]] · [[g_explorer_properties_tricks]] · [[g_collab_drafts_packages]] · [[h_creator_hub_assets_groups]] · [[e_mesh_import_fidelity_lod]]
Linked from: [[lesson_open_cloud_upload]]
