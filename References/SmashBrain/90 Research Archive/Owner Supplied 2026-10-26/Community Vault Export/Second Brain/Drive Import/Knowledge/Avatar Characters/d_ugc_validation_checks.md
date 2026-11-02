> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-avatar-characters
source: "Google Drive folder 'aihivemind' (brain/avatar_characters), imported 2026-10-23, scrubbed"
---
# UGC Validation Tools and Checks
Skills: [[skill_avatar_characters]] (+ [[skill_bug_fixing]])
Source: `roblox-docs/accessories/validation-tool/`, `avatar/validation-system/`
- Blender add-on: Edit > Preferences > Add-ons > Install the Validation Tool .py, enable it, open from the sidebar tab (N panel).
- Maya: run install script via Script Editor; it adds a shelf shortcut.
- Checks: view layer, transforms applied, unused materials, keyframes, attachment position and name, cloth intersection (inner and outer cage), image format. Red = failed, click to select/fix.
- Studio UGC Validation popup: choose accessory type (e.g. PantsAccessory) and Run validation.
- Common fails: AssetBoundsValid, BodyMeshSizesConsistent, TriangleCountBounded, Measure_Dynamic_Head; warnings: cage distance, joint number, texture resolution.
- Pass flow: Studio upload -> fee + submit -> moderation queue -> ready to sell.
- Run validation before every upload; fixing in Studio after import is slower.
Related: [[d_rigid_accessory_pipeline]] · [[d_layered_clothing_pipeline]] · [[d_avatar_setup_tool]]
Used in: [[lesson_hair_shape_matches_head]] · [[lesson_screenshot_check]]
