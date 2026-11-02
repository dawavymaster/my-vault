> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (brain/building_parts), imported 2026-10-23, scrubbed"
---
# Importing Assets: Collision, Shadows, Custom Materials
Skills: [[skill_building_parts]] (+ [[skill_optimization]] [[skill_terrain]])
Source: `roblox-docs/tutorials/environmental-art-curriculum/Section3`, `roblox-docs/tutorials/environmental-art-curriculum/Section5`
- 3D Importer: import as model, keep hierarchy, set pivot to scene origin; check Anchored.
- CollisionFidelity: Box (cheap, blocks doorways), Hull (convex, still fills arches), Default/PreciseConvexDecomposition for walk-through doorways.
- Visualize collision geometry to verify players can pass through door openings.
- CastShadow off on small foliage/decals to save perf; DoubleSided on for single-plane leaves.
- Custom material: MaterialService > MaterialVariant (e.g. Moss_Lumpy_A), BaseMaterial Ground, import Color/Normal/Roughness/Metalness maps.
- Tiling: StudsPerTile ~10, Pattern Organic hides repeats on natural ground.
- "Set as Override" makes the variant replace that base material everywhere (incl. terrain).
- Optimize: remove textures on far/unseen props, reuse meshes, layered transparencies cost fill-rate.
- HSP: forest floor MaterialVariant overriding Grass/Ground with Organic tiling.
Related: [[f_modular_kit_trim_sheets]] · [[lesson_blender_to_studio_import]] · [[lesson_mesh_clone_on_many]]
Used in: [[lesson_catalog_accessory_as_prop]] · [[lesson_cut_wall_openings]] · [[lesson_raise_terrain]] · [[lesson_trim_ring_overlap]] · [[lesson_window_needs_hole]]
