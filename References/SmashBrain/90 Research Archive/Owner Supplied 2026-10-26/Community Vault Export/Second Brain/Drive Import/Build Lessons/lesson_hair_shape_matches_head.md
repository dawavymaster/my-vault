> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: hair base must match the head shape

Back to [[Drive Import Home]] · see [[lesson_hairline_coverage]] · [[lesson_blender_blocky_character]]

- **What happened:** Maple was still "bald" from the **back/top**. The head is a rounded **block**, but the hair base was a **sphere**. The block's corners stuck out through the sphere.
- **Fix:** Block hair base with bevels, a bit bigger than the head on every side: `HairTop` (1.34 × 1.3 × 0.44), `HairBack` (1.34 × 0.26 × 1.02), 2× `HairSide` (0.15 × 0.96 × 0.98). Fringe, strands and ponytail stay on top.
- **Next time:**
  - Hair base shape = head shape + margin. A round cap only fits a round head.
  - Screenshot **front, back and top** before exporting. The front view alone hid this twice.
- Saved the export script as Blender text block `maple_export` (run with `exec`, result in `EXPORT`), so re-exporting is one short call.

## Brain links
Skills: [[skill_avatar_characters]]
Related: [[e_layered_clothing_cages]] · [[f_animation_editor_publish]] · [[d_dynamic_heads_facs]] · [[g_layered_clothing_creature_pipeline]] · [[e_blender_fbx_export_roblox]] · [[d_ugc_validation_checks]]
