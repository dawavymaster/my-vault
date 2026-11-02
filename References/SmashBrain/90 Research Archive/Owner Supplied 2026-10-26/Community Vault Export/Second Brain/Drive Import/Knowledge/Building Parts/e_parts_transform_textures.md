> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (brain/building_parts), imported 2026-10-23, scrubbed"
---
# Part Transforms, Textures and Decals
Skills: [[skill_building_parts]] (+ [[skill_studio_workflow]])
Source: `roblox-docs/modeling/parts`, `roblox-docs/modeling/textures-decals`
- Basic shapes: Block, Wedge, CornerWedge, Cylinder, Sphere; MeshPart for anything custom.
- Move tool: Local vs World orientation toggle (Ctrl+L, "L" indicator); type exact distance in the drag indicator box.
- Snapping: drag with grab point onto surfaces/edges; ruler snap; pivot snapping to align a moving part's pivot.
- While dragging: T = tilt, R = rotate 90 degrees.
- Decal = one image stretched over one face; Texture = tiled image with `StudsPerTileU/V` and `OffsetStudsU/V`.
- Example: 8x6-stud face, StudsPerTile 2 = 4x3 repeats; offset slides the pattern (scrolling textures by tweening offset).
- `Texture.Transparency` (e.g. 0.4) and `Color3` tint (white keeps original; Color3 255,0,100 tints pink).
- Face orientation indicator shows which Face (Front/Top...) the decal targets.
- Blender: Image Texture node -> Base Color; Maya: assign standard surface + bump2d with Tangent Space Normals for normal maps.
- HSP: grime/blood/sign decals on walls; tiled plank Texture for floors.
Related: [[lesson_flat_detail_layers]] · [[e_material_variants_physical_props]] · [[e_cframe_positioning_patterns]]
Used in: [[lesson_screenshot_check]] · [[lesson_upgrade_scripted_models]] · roblox_studio_setup (not imported)
