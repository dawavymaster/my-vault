> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-terrain
source: "Google Drive folder 'aihivemind' (brain/terrain), imported 2026-10-23, scrubbed"
---
# Terrain Materials, Colormaps and Heightmaps
Skills: [[skill_terrain]] (+ [[skill_map_building]], [[skill_color_theory]])
Source: `roblox-docs/modeling/terrain`
- 22 terrain materials: Asphalt, Basalt, Brick, Cobblestone, Concrete, CrackedLava, Glacier, Grass, Ground, Ice, LeafyGrass, Limestone, Mud, Pavement, Rock, Salt, Sand, Sandstone, Slate, Snow, WoodPlanks, Water.
- Import heightmap (grayscale: white high, black low) + colormap in Terrain Editor > Import; colormap pixels pick material by exact color.
- Colormap key hex: Air FFFFFF, Asphalt 737B6B, Basalt 1E1E25, Brick 8A563E, Cobblestone 847B5A, Concrete 7F663F, CrackedLava E89C4A, Glacier 65B0EA, Grass 6A7F3F, Ground 665C3B, Ice 81C2E0, LeafyGrass 73844A.
- Limestone CEAD94, Mud 3A2E24, Pavement 94948C, Rock 666C6F, Salt C6BDB5, Sand 8F7E5F, Sandstone 895A47, Slate 3F7F6B, Snow C3C7DA, WoodPlanks 8B6D4F, Water 0C545C.
- `Terrain:SetMaterialColor(Enum.Material.Grass, Color3)` recolors a material globally (fantasy pink grass, blue tundra).
- `MaterialService` variants can also override terrain material look.
- Grass blades: `Terrain.Decoration = true`, `GrassLength` 0.1-1 controls blade height (taller = wilder field).
- Water: set WaterColor, WaterTransparency, WaterWaveSize/Speed, WaterReflectance on Terrain.
- HSP: forest floor = Ground/Mud/LeafyGrass mix, recolor Grass darker olive (~4F5A30) for gloom; keep Decoration on near paths only if perf allows.
Related: [[lesson_raise_terrain]] · hsp_forest (not imported) · [[survival_forest_scenes]]
Used in: [[lesson_pavement_rejected]]
Linked from: [[e_material_variants_physical_props]] · [[k_procedural_noise_terrain]]
