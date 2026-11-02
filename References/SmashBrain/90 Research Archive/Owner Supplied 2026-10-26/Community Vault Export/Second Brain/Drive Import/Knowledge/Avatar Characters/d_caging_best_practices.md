> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-avatar-characters
source: "Google Drive folder 'aihivemind' (brain/avatar_characters), imported 2026-10-23, scrubbed"
---
# Cage Best Practices for Layered Clothing
Skills: [[skill_avatar_characters]] (+ [[skill_modeling_blender]])
Source: `roblox-docs/accessories/caging-best-practices/`
- Outer cage must fully cover the garment; any poking-through geometry clips over outer layers.
- Inner and outer cage must not be identical; outer needs a small gap outside the mesh or stacking breaks.
- Outer cage must never sit inside the inner cage (inverted = crumpled clothing).
- Keep even vert spacing; uneven bunching makes stretch artifacts.
- Do not stack/merge vertices; keep vert count the same as the template.
- Keep cage symmetric and follow joints (elbows, knees) so deformation bends at the right place.
- Large protrusions (hood, puffy sleeves, wings): extend the outer cage around them instead of leaving them outside.
- Never delete cage parts (missing hands/feet) even if the garment does not cover them.
- Items under the inner cage (tight shirt) get pushed out by layers above; check with a jacket on top.
- Orbiting/floating accessories (pet) still need cages placed near the body region they follow.
Related: [[d_layered_clothing_pipeline]] · [[d_makeup_face_decals]]
Used in: [[lesson_3d_over_clothing]] · [[lesson_ellipsoid_hair]] · [[lesson_trim_ring_overlap]] · [[model_making]]
