> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: flat ground details (decals made of parts)

Back to [[Drive Import Home]] · see hsp_lobby (not imported) · [[lesson_folders_vs_models]]

- **Task:** make the lobby pavement look far better: curb, weathering patches, puddles, cracks + moss, grass tufts, autumn leaves, drains, manhole, and a stone ring inlay with an 8-point star. 745+ parts in `Lobby.PavementDetail` (sub-folders per type).
- **Layering flat parts:** each layer must have its **top face** above the one below. For cylinder discs that means `center + thickness/2`, not just the center offset. The star (center +0.03) sat under the inner ring's top (+0.045) and was invisible. Stack tops ~0.01 apart.
- **Flat disc:** Cylinder part sized `(thickness, d1, d2)` rotated `Angles(0, 0, rad(90))`. Its axis is X, so turning it makes it lie flat.
- **Only place on open ground:** raycast from the sky and accept only if the **first hit is the pavement** (skips under the cabin and the lifts).
- **Night look:**
  - Dark glossy "Glass" puddles read as **black holes** at night. Lighter blue-gray SmoothPlastic, Transparency 0.45, Reflectance 0.45 reads as wet.
  - Leaves under ~0.4 studs vanish. ~0.5–0.75 is the right size.
  - Weathering patches need Transparency ≤ 0.5 to show at all.
- **Curb that meets raised terrain:** sample the terrain height 2 studs outside the edge (raycast including only Terrain) and make each curb block `clamp(terrain - top + 0.35, 0.35, 2.5)` tall.
- **Pick an open spot automatically:** grid-search candidates, score = how many of 9 sample points hit open pavement × 100 − distance to center.
- Use a fixed `Random.new(seed)` so a rebuild gives the same layout.

## Brain links
Skills: [[skill_map_building]] · [[skill_design_general]]
Related: [[survival_forest_scenes]] · [[h_youtube_video_thumbnail_style]] · [[f_terrain_editor_tools]] · [[f_modular_kit_trim_sheets]] · [[d_nine_slice_images]] · [[f_greybox_level_layout]]
Linked from: [[e_parts_transform_textures]] · [[lesson_pavement_rejected]] · [[o_blocky_prop_proportions]]
