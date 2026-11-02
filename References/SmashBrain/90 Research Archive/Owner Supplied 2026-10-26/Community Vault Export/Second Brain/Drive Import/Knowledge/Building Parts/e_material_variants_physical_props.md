> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (brain/building_parts), imported 2026-10-23, scrubbed"
---
# MaterialVariants, Material Generator and Physical Properties
Skills: [[skill_building_parts]] (+ [[skill_physics]], [[skill_modeling_blender]])
Source: `roblox-docs/modeling/materials`
- Custom materials live as `MaterialVariant` instances inside `MaterialService`; a part uses one by setting `Material` (base, e.g. SmoothPlastic) + `MaterialVariant` = variant name.
- Override a base material everywhere: in MaterialService properties, set e.g. `SmoothPlastic` -> `StainedGlassMaterial` ("view override" list per base material: Rock, Sand, Slate, Wood...).
- Material Generator (AI) makes tileable variants from a prompt (stones, stained glass, rusted metal, floral fabric); 4 options per prompt, preview on selected part, then save.
- Expanded options: `StudsPerTile` (texture repeat size, e.g. 10), `Pattern` Regular vs Organic (organic breaks visible tiling), base material for physics/sound.
- Part physics: tick `CustomPhysicalProperties`, then set Density (0.7), Elasticity (0.5), ElasticityWeight, Friction (0.2), FrictionWeight. Ice = low friction, rubber = high elasticity.
- If a MaterialVariant defines physical properties, it overrides the part's (greyed out with "Overridden by").
- Glass look: Transparency ~0.05-0.3 + Reflectance 0; Neon material glows (good for emissive signs).
- HSP: make rotten-wood, mossy-stone and rusted-metal variants with Organic pattern for forest props.
Related: [[e_surface_appearance_pbr_maps]] · [[e_terrain_materials_colormap]] · [[lesson_parts_vs_blender]]
Used in: [[lesson_blender_furniture_set]] · [[lesson_catalog_accessory_as_prop]] · [[lesson_open_cloud_upload]] · [[lesson_trim_ring_overlap]] · [[lesson_upgrade_scripted_models]]
Linked from: [[e_parts_transform_textures]]
