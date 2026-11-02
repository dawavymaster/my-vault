> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: check builds with a screenshot

Back to [[Drive Import Home]] · see [[model_making]] · ai_workflow (not imported)

- **What happened:** I built 51 detail parts on hsp_ranger_maple_model (not imported) by numbers, then checked with `screen_capture`.
- **Why it matters:** Coordinates alone don't show overlap, hidden parts or bad colors. One image caught it all.
- **How:** `screen_capture(capture_id, studio_id, camera_position, look_at_position)`. Pass the camera args so it moves temporarily. **Don't** set `workspace.CurrentCamera.CFrame` by hand, because that moves the user's own edit view.
- **Next time:** Build, take one screenshot from the player's view, fix, done. Pick the angle players actually see (here: over the counter).

## Brain links
Skills: [[skill_studio_workflow]] · [[skill_bug_fixing]]
Related: [[g_studio_playtest_emulation]] · [[g_script_debugger_tools]] · [[g_collab_drafts_packages]] · [[e_parts_transform_textures]] · [[d_ugc_validation_checks]] · [[d_style_editor_tokens_themes]]
Linked from: [[n_release_gate_checklist]]
