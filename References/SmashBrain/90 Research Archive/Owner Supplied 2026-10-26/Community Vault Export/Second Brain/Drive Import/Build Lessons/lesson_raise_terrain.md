> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: raise terrain by a non-grid amount

Back to [[Drive Import Home]] · see hsp_lobby (not imported) · hsp_world_layout (not imported)

- **Task:** lift the lobby terrain by 3 studs.
- **Problem:** terrain voxels are 4 studs, so `CopyRegion`/`PasteRegion` can only move whole cells (4, 8…). 3 studs can't be done that way.
- **Fix (heightmap lift):** `ReadVoxels(region, 4)` → for each x/z column: find its lowest solid cell, column height `h = sum(occupancy)`, top material → new height `h + 0.75` cells → refill occupancy from the base up (`clamp(newH - i, 0, 1)`), new cells get the top material → `WriteVoxels`. Wrap it in ChangeHistory. Average lift checked = 3.00.
- **Find the real terrain bounds first:** `Terrain.MaxExtents` is useless (±32000). Read a big region once and find the min/max non-Air cells. Lobby terrain was x/z ±240, y -16..0, no water.
- `MaxExtents` returns `Vector3int16`, with no `ToVector3`.
- **Caveat:** this assumes no overhangs, caves or water (it would flatten them). Check for water first.
- **Side effect:** parts sitting on the old ground (paths, props, foundations) can end up 3 studs deep.

## Brain links
Skills: [[skill_terrain]]
Related: [[f_terrain_editor_tools]] · [[g_terrain_editor_tools]] · [[e_terrain_materials_colormap]] · [[f_polish_pass_environment]] · [[f_import_collision_materials]]
Linked from: [[k_procedural_noise_terrain]] · [[l_procedural_tile_maps]]
