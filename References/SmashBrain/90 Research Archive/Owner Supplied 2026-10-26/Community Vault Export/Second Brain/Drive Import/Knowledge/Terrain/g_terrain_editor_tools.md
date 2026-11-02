> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-terrain
source: "Google Drive folder 'aihivemind' (brain/terrain), imported 2026-10-23, scrubbed"
---
# Terrain Editor Tools and Terrain Properties
Skills: [[skill_terrain]] (+ [[skill_studio_workflow]])
Source: `roblox-docs/studio/terrain-editor`, `studio/properties` (Terrain-*), `studio/material-manager`, `studio/texture-generator`
- Create tab: Import (heightmap/colormap), Generate (procedural biomes), Clear.
- Edit tab: Select, Transform (move/rotate/scale a region box), Fill, Sea Level, Draw, Sculpt, Smooth, Paint, Flatten. Brush shape sphere/cube/cylinder + Base Size.
- Region tools (Select/Transform/Fill) work on a box of voxels: copy a cliff, rotate, fill with water.
- Terrain props: Decoration (animated grass) + GrassLength 0.1-1, MaterialColors per material, WaterColor, WaterReflectance, Clouds child under Terrain.
- Custom terrain looks: Material Manager > Terrain Details lets a variant use different Top / Side / Bottom textures (e.g. snow top, rock side).
- Workspace.GlobalWind (e.g. 50,0,0) sways grass, clouds and particles with WindAffectsDrag.
- Texture Generator: AI texture on a mesh from a prompt; Fast for previews, Quality for final.
- HSP: darken grass MaterialColors and use short GrassLength for a dead forest floor.
Related: [[lesson_raise_terrain]] · hsp_forest (not imported) · [[survival_forest_scenes]]
Used in: [[lesson_roblox_blender_plugin]]
