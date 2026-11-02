> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (brain/building_parts), imported 2026-10-23, scrubbed"
---
# Solid Modeling (CSG), Fragment, Sweep and Procedural Models
Skills: [[skill_building_parts]] (+ [[skill_studio_workflow]], [[skill_roblox_api]])
Source: `roblox-docs/modeling/solid-modeling`, `roblox-docs/modeling/procedural-models`
- Union (Ctrl+Shift+G) merges parts; Negate (Ctrl+Shift+N) marks a part as hole-cutter; Intersect keeps only overlap; Subtract cuts directly.
- Negated part in a union = cutout (door hole, arch). Separate (Ctrl+Shift+U) undoes.
- Script API: `part:SubtractAsync({cutter})`, `UnionAsync`, `IntersectAsync` - runtime holes, destructible walls.
- Fragment tool splits a part into chunks (simple, localized around a point, stencil-shaped, multiple pieces) for breakable bridges/walls.
- `SmoothingAngle` on union: 0 = faceted, 30-45 = smooth curves across faces.
- Sweep part: drag a profile along a path for springs, slides, crinkled shapes.
- Mesh must be watertight for CSG: open edges, overlapping or non-manifold faces break unions (Not-Watertight examples).
- Procedural Models: a ProceduralModel instance with a generator script builds geometry inside a Bounds; resizing (2x size vs 2x scale) regenerates instead of stretching (table grows more chairs).
- Simple grouping: Model with Part1/Part2/Script; set PrimaryPart for pivot moves.
Related: [[lesson_cut_wall_openings]] · [[lesson_window_needs_hole]] · [[lesson_folders_vs_models]]
Used in: roblox_studio_setup (not imported)
Linked from: [[i_procedural_models]] · [[o_bpy_modifier_recipes]]
