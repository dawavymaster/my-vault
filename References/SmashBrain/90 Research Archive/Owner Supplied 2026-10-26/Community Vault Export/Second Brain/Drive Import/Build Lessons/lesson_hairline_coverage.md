> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: hairline must cover the forehead

Back to [[Drive Import Home]] · see [[lesson_blender_blocky_character]] · hsp_ranger_maple_model (not imported)

- **What happened:** Blender Maple looked **bald**. Skin showed between the hat brim and her bangs.
- **Why:** The hair cap's face cut-out went too high (cut at z > +0.2 above the head center), and the bangs were only thin strands with gaps.
- **Fix:** Cut the cap only below brow level (z < -0.02). Add a solid **Fringe** ellipsoid across the forehead (1.3 × 0.26 × 0.42 scale of r 0.5, tilted -7°) **under** the strands, plus **Temple** pieces on each side.
- **Next time:** Hair = solid base layer first (cap + fringe), then strands on top for detail. Check the front view at eye level: no skin between the brows and the hat.

## Brain links
Skills: [[skill_avatar_characters]]
Related: [[e_layered_clothing_cages]] · [[f_animation_editor_publish]] · [[d_makeup_face_decals]] · [[d_dynamic_heads_facs]] · [[d_avatar_body_rig_specs]] · [[g_layered_clothing_creature_pipeline]]
Linked from: [[lesson_hair_shape_matches_head]]
