> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-modeling-blender
source: "Google Drive folder 'aihivemind' (brain/modeling_blender), imported 2026-10-23, scrubbed"
---
# SurfaceAppearance PBR Maps
Skills: [[skill_modeling_blender]] (+ [[skill_building_parts]], [[skill_avatar_characters]])
Source: `roblox-docs/modeling/surface-appearance`
- Add `SurfaceAppearance` as child of a MeshPart; it replaces TextureID with ColorMap, NormalMap, MetalnessMap, RoughnessMap (+ EmissiveMaskMap).
- ColorMap = albedo; NormalMap = purple-blue tangent-space map (flat = RGB 128,128,255) adds fake bumps without polys.
- Metalness: black 0 = dielectric (plastic/wood), white 1 = metal reflecting the sky; use 0 or 1, rarely mid values.
- Roughness: 0 = glossy mirror highlight, 1 = matte; most real surfaces 0.4-0.8. Glossy plastic low, rubber/cloth high.
- Emissive: EmissiveMaskMap (white = glow) * `EmissiveStrength` (full/half) * `EmissiveTint` (e.g. magenta); great for jack-o-lantern eyes, screens, windows at night.
- AlphaMode: Overlay (alpha shows Color underneath part), Transparency (alpha cuts holes, for leaves/fences/nets), TintMask (alpha marks where `Color` property tints, e.g. recolorable bricks).
- `Color` property tints the ColorMap; good for many variants from one texture.
- Material reference set: satin, suede, leather, fur, scales, skin, wax, marble, jade, painted/pure/worn metal, glass, plastics, wood, denim, nylon, wool - each is mostly a roughness+metalness+normal combo.
- Layered clothing: use real normal + roughness, specular-vs-standard look differs; skin tone maps mask where avatar skin color shows.
- HSP: forest foliage cards use Transparency alpha mode; flashlight-lit wood needs roughness ~0.7, metalness 0.
Related: [[e_material_variants_physical_props]] · [[lesson_blender_to_studio_import]] · [[particle_texture_basics]]
Used in: [[lesson_lift_rebuild]] · [[model_making]]
Linked from: [[e_mesh_import_fidelity_lod]] · [[i_mesh_texture_specs]] · [[o_bpy_materials_and_roblox_export]]
