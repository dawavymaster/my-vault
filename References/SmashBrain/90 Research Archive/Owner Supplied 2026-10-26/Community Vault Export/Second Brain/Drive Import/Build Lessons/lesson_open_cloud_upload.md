> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: auto-upload to Roblox with Open Cloud (no screen control)

Back to [[Drive Import Home]] · see [[lesson_roblox_blender_plugin]] · [[lesson_blender_to_studio_import]] · blender_setup (not imported)

- **Works (2026-10-23).** Pipeline: Blender builds → export one FBX per prop → upload from **Blender's Python** to the Open Cloud Assets API → poll the operation → `insert_asset(assetId)` in Studio via the Roblox MCP. No clicks, no screen control.
- **Key:** the user's Open Cloud key (Assets API read+write) lives in `<your user folder>\Documents\api key.txt`. The script reads it on the user's PC. **Never print, return or store the key anywhere else.** Creator userId <creatorId> (zeta).
- **Helpers:** Blender text block `rbx_up` (re-create it if Blender restarts) with:
  - `export_piece(piece, objs, path)`: bake + join by material, keep the markers, FBX export.
  - `rbx_upload(fbx, name)`: multipart POST `https://apis.roblox.com/assets/v1/assets`, part `request` (JSON: assetType "Model", displayName, description, creationContext.creator.userId) + part `fileContent` (model/fbx), header `x-api-key`. Returns `{path: "operations/<id>"}`.
  - `rbx_op(path)`: GET `/assets/v1/<path>` until `done`. Then `response.assetId` + `moderationResult`.
- Test: HayBale → asset **<assetId>**, Approved within seconds. Inserted as a Model (package) with MeshParts `Piece__Mat` (+ markers). Colors still need setting by name, the same as a manual import.
- Each upload takes ~2–6 s. Poll in a separate call (MCP timeout 60 s).

## Brain links
Skills: [[skill_studio_workflow]] · [[skill_modeling_blender]]
Related: [[g_collab_drafts_packages]] · [[h_creator_hub_assets_groups]] · [[d_rigid_accessory_pipeline]] · [[d_layered_clothing_pipeline]] · [[g_developer_modules_setup]] · [[e_material_variants_physical_props]]
Linked from: [[j_open_cloud_keys_limits]] · [[k_ci_cd_open_cloud_tests]]
