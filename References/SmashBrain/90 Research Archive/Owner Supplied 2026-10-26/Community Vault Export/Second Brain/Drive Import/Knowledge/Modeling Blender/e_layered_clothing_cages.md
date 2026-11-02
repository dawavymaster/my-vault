> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-modeling-blender
source: "Google Drive folder 'aihivemind' (brain/modeling_blender), imported 2026-10-23, scrubbed"
---
# Layered Clothing Cages and WrapLayer
Skills: [[skill_modeling_blender]] (+ [[skill_avatar_characters]])
Source: `roblox-docs/modeling/cage-meshes`, `roblox-docs/modeling/skinned-meshes`
- Layered accessory = render mesh + `_InnerCage` + `_OuterCage` meshes (Blender names: `Item`, `Item_InnerCage`, `Item_OuterCage`).
- Inner cage sits on the body under the clothing; outer cage wraps the clothing outside. Both must keep SAME vertex count/order and UVs as the base cage template (importer warns "cage vertices don't match").
- Never add/delete cage verts; only move them. Check UV-OuterCage against UV-Map template.
- Body/target side: `WrapTarget` (with its `_OuterCage`) on the body mesh; clothing side: `WrapLayer` child.
- Stack layers with `WrapLayer.Order` (higher = outer, jacket over shirt); a WeldConstraint holds each layer to the target.
- 3D Importer auto-detects cages, shows them in import queue; fix warnings (missing diffuse texture path, cage mismatch) before import.
- Caps/edges: keep holes for neck/wrists modeled; mesh must be watertight-ish for clean deformation.
- Attachments (collar, grips left/right) define where accessories and tools mount; name them exactly as Roblox standard.
- Test with the Calisthenics Tool Blender add-on: play walk/run/idle, try Normal/Slender body sizes, then Export as FBX.
Related: [[e_blender_fbx_export_roblox]] · [[lesson_catalog_accessory_as_prop]] · [[lesson_blender_blocky_character]]
Used in: hsp_ranger_maple_model (not imported) · [[lesson_3d_over_clothing]] · [[lesson_ellipsoid_hair]] · [[lesson_hair_shape_matches_head]] · [[lesson_hairline_coverage]] · [[lesson_lift_rebuild]] · [[lesson_trim_ring_overlap]] · [[model_making]]
