> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-terrain
source: "Google Drive folder 'aihivemind' (brain/terrain), imported 2026-10-23, scrubbed"
---
# Procedural Noise Terrain
Skills: [[skill_terrain]] (+ [[skill_optimization]], [[skill_map_building]])
Source: `gist stravant/3929795 (terrain.lua); gist BomberFish/b4be64291c5553f4d165ebd433a7e44d`
- Height = layered noise. Base layer (big wavelength ~70) + masks that decide WHERE features appear (plains mask 80, crags mask 100) + detail layers (28, 14).
- Mask trick: `feature * mask`; raise to a power (`mf^(1.5+quant)`) -> higher power = sparser hills.
- Combine with `max(cragsTerm, hillsTerm)` so one feature wins instead of adding into mush.
- Apply a curve (`quad_curve`) to raw noise for flatter valleys, sharper peaks.
- Pre-compute noise maps per wavelength and cache; noise is the slow part. Yield (`task.wait`) between rows to avoid timeouts.
- Extra passes: cliffs carving, water mask, sand near water, colormap, trees.
- Trees: tree-density noise (wavelength 100+200) > threshold AND grass AND not water -> place tree. Gives natural clumps + clearings (good for HSP forest).
- Use modern API: `Terrain:FillBlock` / `WriteVoxels` (old gist uses legacy SetCells). `math.noise(x/scale, z/scale, seed)` - pass seed or every run looks the same.
- Anti-pattern (BomberFish gist): one Part per cell over 1025x1025 = ~1M parts, overlapping loops making duplicates, seed computed but unused. Use Terrain voxels or chunk around player instead.
Related: [[e_terrain_materials_colormap]] · [[lesson_raise_terrain]] · [[survival_forest_scenes]] · [[g_streaming_slim_lod]]
