> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-modeling-blender
source: "Google Drive folder 'aihivemind' (brain/modeling_blender), imported 2026-10-23, scrubbed"
---
# Mesh and Texture Specs for Import
Skills: [[skill_modeling_blender]] (+ [[skill_optimization]], [[skill_avatar_characters]])
Source: `creator-docs/content/en-us/art/modeling/specifications.md`, `.../texture-specifications.md`
- Hard cap 20,000 triangles per mesh; watertight, quads where possible, no zero-thickness geo.
- Rigs: bones frozen (scale 1,1,1, rot 0,0,0), root at 0,0,0, max 4 influences per vertex, no weights on root.
- One animation track per FBX export; export each animation separately.
- Cages: name `<Mesh>_InnerCage` / `<Mesh>_OuterCage`; never delete cage verts or edit cage UVs.
- Textures: png/jpg/tga/bmp, up to 4096x4096; engine streams low-res first.
- Texel guide: 5x5 stud object 256px, 10x10 512px, 20x20 1024px. Parts show 1024px per 8x8 studs; terrain 512px per 8x8.
- PBR maps: Albedo RGB, Normal RGB OpenGL tangent space (flip green if from DirectX), Roughness/Metalness/Emissive single-channel 8-bit.
- PBR budget: ~256px per 2x2x2 stud volume; 1024 max for full-body items; rigid accessory non-albedo max 256.
- One material and one UV set per mesh; UVs inside 0-1.
- Many textures on screen may get downsampled automatically.
Related: [[e_mesh_import_fidelity_lod]] · [[e_surface_appearance_pbr_maps]] · [[e_blender_fbx_export_roblox]] · [[d_rigid_accessory_pipeline]]
