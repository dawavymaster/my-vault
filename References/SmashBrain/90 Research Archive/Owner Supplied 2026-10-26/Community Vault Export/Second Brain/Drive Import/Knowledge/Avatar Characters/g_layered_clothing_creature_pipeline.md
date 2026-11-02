> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-avatar-characters
source: "Google Drive folder 'aihivemind' (brain/avatar_characters), imported 2026-10-23, scrubbed"
---
# Layered Clothing Cages and Custom Creature Pipeline
Skills: [[skill_avatar_characters]] (+ [[skill_modeling_blender]], [[skill_vfx_particles]])
Source: `roblox-docs/resources/beyond-the-dark/layered-clothing`, `beyond-the-dark/custom-characters`, `beyond-the-dark/building-architecture`
- Layered clothing needs an inner cage (fits body) and outer cage (clothing shell); cage UVs must not change from the template.
- Skin clothing to the R15 rig; smooth weights at shoulders/knees - bad skinning tears at bends. Check by posing.
- Keep seams on the clothing along natural lines; replace hands/feet meshes when gloves/boots cover them.
- Texturing: SurfaceAppearance with ColorMap, NormalMap, RoughnessMap, MetalnessMap; AlphaMode Overlay lets body color show through masked areas.
- Accessories (helmet, backpack) as Accessory with attachments; separate mesh for helmet glass.
- Creatures: model in Maya/Blender, rig, export FBX; glowing eyes/tentacles via Neon parts + PointLight/SurfaceLight + ParticleEmitter children under a VFX folder.
- Architecture: trim sheets (one texture with strips: trims, grates, panels) reused across many meshes = fewer textures, consistent detail.
- PBR set per trim: color, normal (purple), roughness, metal maps.
Related: [[lesson_blender_blocky_character]] · [[lesson_blender_to_studio_import]] · [[particle_texture_basics]]
Used in: [[lesson_ellipsoid_hair]] · [[lesson_hair_shape_matches_head]] · [[lesson_hairline_coverage]] · [[lesson_parts_vs_blender]]
