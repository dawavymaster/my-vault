> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-avatar-characters
source: "Google Drive folder 'aihivemind' (brain/avatar_characters), imported 2026-10-23, scrubbed"
---
# Avatar Makeup (Face Decal Layers)
Skills: [[skill_avatar_characters]] (+ [[skill_color_theory]])
Source: `roblox-docs/makeup/`, `avatar-anatomy/makeup/`, `avatar/avatar-iec-makeup/`
- Makeup = texture decal layered over a head, in 3 slots: Face, Eyes, Lips. They stack (face + eyes + lips).
- Tools: model in Blender/Maya (.blend/.ma), paint in Substance Painter (.spp), Procreate or Photoshop, export PNG.
- Texture set per item: `<Region>_Color.png`, `_Metallic`, `_Normal`, `_Roughness` (e.g. Lips_Color.png).
- Paint on the Roblox reference head UVs; hide the background layer and export transparent PNG.
- Studio data: Makeup items are decals using WrapTextureTransfer under the head; face accessories (Eyebrows, Eyelashes) are separate meshes with inner/outer cages.
- Blender: TransferTexture_Face_01, _Eyes_01, _Lips_01 objects inside a Makeup collection; swap image in the Image Texture node to preview.
- Head cage rules for makeup: cover all regions (no missing eyebrows), cage tight to the surface, equidistant verts, vertex on middle axis, follow eye, nose, mouth, ears, neck and hairline loops.
- Can be sold in-experience via Avatar Creation Token with type Makeup.
Related: [[d_dynamic_heads_facs]] · [[d_caging_best_practices]]
Used in: hsp_ranger_maple_model (not imported) · [[lesson_3d_over_clothing]] · [[lesson_blender_blocky_character]] · [[lesson_ellipsoid_hair]] · [[lesson_hairline_coverage]]
