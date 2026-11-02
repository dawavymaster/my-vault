> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-avatar-characters
source: "Google Drive folder 'aihivemind' (brain/avatar_characters), imported 2026-10-23, scrubbed"
---
# Rigid Accessory Pipeline (Blender to Marketplace)
Skills: [[skill_avatar_characters]] (+ [[skill_modeling_blender]])
Source: `roblox-docs/art/accessories/creating-rigid/`, `art/accessories/*Example*`, `accessories/rigid-accessory-blender.png`
- Workflow: Model -> Texture -> Export -> Import into Studio -> Accessory Fitting Tool (AFT) -> Upload/Moderation -> Publish.
- In Blender set Scale 1.0 on all axes and Object > Apply > All Transforms before export.
- Include an Empty/attachment object named like the target (e.g. `BodyBack_Att` for a bow) so Studio knows where it attaches.
- FBX export: Path Mode = Copy (embed textures), Apply Scalings = FBX Units Scale, Forward -Z, Up Y, Apply Unit on.
- Import with 3D Importer, then add a SurfaceAppearance to the MeshPart: ColorMap (ALB), MetalnessMap (MET), NormalMap (NOR), RoughnessMap (RGH).
- Name textures `TXT_<Name>_ALB/_MET/_NOR/_RGH`; in Blender wire them to Principled BSDF (normal through Normal Map node, MET/RGH as Non-Color).
- AFT: Asset Type = Accessory + subtype (Hat, Back, Front, Eyebrows...), pick the MeshPart, choose body scale type (Classic / Proportions Normal / Realistic Normal), test on preview bodies and animations.
- Result hierarchy: Accessory > Handle (AvatarPartScaleType, <Region>Attachment, TouchInterest, SurfaceAppearance).
- Keep triangle count and texture size in budget or validation fails.
- A rigid accessory is also a cheap game prop: see catalog-as-prop lesson.
Related: [[lesson_blender_to_studio_import]] · [[lesson_catalog_accessory_as_prop]] · [[d_layered_clothing_pipeline]] · [[d_ugc_validation_checks]]
Used in: blender_setup (not imported) · [[lesson_3d_over_clothing]] · [[lesson_blender_blocky_character]] · [[lesson_blender_furniture_set]] · [[lesson_open_cloud_upload]] · [[lesson_parts_vs_blender]]
Linked from: [[i_mesh_texture_specs]]
