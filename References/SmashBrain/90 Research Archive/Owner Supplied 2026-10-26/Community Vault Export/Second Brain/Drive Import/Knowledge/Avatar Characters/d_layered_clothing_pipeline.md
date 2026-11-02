> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-avatar-characters
source: "Google Drive folder 'aihivemind' (brain/avatar_characters), imported 2026-10-23, scrubbed"
---
# Layered Clothing Pipeline (Cages, Rig, Export)
Skills: [[skill_avatar_characters]] (+ [[skill_modeling_blender]])
Source: `roblox-docs/art/accessories/creating/`, `accessories/lc-*`, `art/resources/`
- Start from Roblox mannequin + Clothing-Cage resource files; File > Append the Armature and cage objects into your .blend.
- Model the garment over the mannequin, keep it watertight-looking (close top/bottom openings), clear vertex colors, keep clean quad-ish wireframe.
- Cages: duplicate the body cage, rename `<Name>_InnerCage` and `<Name>_OuterCage`. Inner hugs the body, outer wraps the garment. Do not add/delete cage verts (vertex order must match template).
- Outliner layout: Armature > Pose > garment mesh; Cage collection holds both cages.
- Rig: parent garment to Armature with Automatic Weights, then test poses (raise arms, bend legs). Show bones In Front to check.
- Texture: UV unwrap, Image Texture into Base Color; Apply All Transforms first.
- Export FBX with cages + armature (Maya: include animation if testing). Import in Studio as Layered Accessory.
- AFT: Asset Type = Clothing + subtype (Shirt, Jacket, Pants, Shorts...), Body type (Realistic Normal etc.). Result: Accessory > Handle with WrapLayer + Attachment + SurfaceAppearance.
- Layered clothing stretches over any body and stacks (shirt under jacket) via cages.
Related: [[d_caging_best_practices]] · [[d_rigid_accessory_pipeline]] · [[lesson_blender_to_studio_import]] · [[d_ugc_validation_checks]]
Used in: hsp_ranger_maple_model (not imported) · [[lesson_3d_over_clothing]] · [[lesson_blender_blocky_character]] · [[lesson_open_cloud_upload]] · [[lesson_parts_vs_blender]] · [[model_making]]
