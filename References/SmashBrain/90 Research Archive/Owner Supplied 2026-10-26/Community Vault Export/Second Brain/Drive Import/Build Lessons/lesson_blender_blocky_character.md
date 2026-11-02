> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: Blender characters must keep the blocky Roblox feel

Back to [[Drive Import Home]] · see blender_setup (not imported) · hsp_ranger_maple_model (not imported) · [[lesson_parts_vs_blender]]

- **What happened:** First Blender Maple was a smooth "doll": round head, tapered limbs, subsurf everywhere, 3D eyes. User: "remember we still want that blocky Roblox feel".
- **Style rule:**
  - Body = **crisp blocks** with small bevels (0.06), no subsurf. Classic sizes: legs 1×1×2, torso 2×1×2, arms 1×1×2, head ~1.2 rounded block (bevel 0.26).
  - Face = **flat decal-like** dots (spheres squashed to 0.18 depth on the face plane), no nose.
  - Detail = flat raised plates on the blocks (pockets, tie, badge, belt, patches, laces).
  - Hair + hat = smooth **accessory** meshes, like real Roblox accessories.
- **Triangle budget:** First export: hair 41k tris (Roblox limit ~20k per MeshPart), 173k total. Fixed with low segments (spheres 16×8, tubes res 6, bevel_resolution 2, subsurf ≤ 1) → max 6.1k, 25.8k total.
- **Pipeline that worked:**
  - Helpers stored in a Blender text block `maple_helpers`, run with `exec()` each call (saves tokens).
  - Build into collection `Maple` → bake curves/modifiers with `new_from_object` → join by material into `Maple_<Material>` objects → triangulate → FBX export.
  - Files: `<your user folder>\<project folder>\ranger_maple.fbx` + `.blend`.
- **Gotcha:** `execute_blender_code` needs `result` to be a dict, not a string.
- **Next time:** Ask/assume the blocky style up front for any Roblox character. Check tri counts before export.

## Brain links
Skills: [[skill_modeling_blender]] · [[skill_avatar_characters]]
Related: [[d_avatar_body_rig_specs]] · [[d_rigid_accessory_pipeline]] · [[d_layered_clothing_pipeline]] · [[g_layered_clothing_creature_pipeline]] · [[d_makeup_face_decals]] · [[d_classic_clothing_templates]]
Linked from: [[c_combat_animation_sets]] · [[e_animation_editor_curves_ik]] · [[e_layered_clothing_cages]] · [[f_animation_editor_publish]] · [[lesson_blender_to_studio_import]] · [[lesson_hair_shape_matches_head]] · [[lesson_hairline_coverage]]
