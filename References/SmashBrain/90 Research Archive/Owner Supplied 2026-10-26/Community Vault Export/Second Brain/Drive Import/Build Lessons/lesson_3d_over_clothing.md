> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: 3D detail over printed clothing

Back to [[Drive Import Home]] · see [[model_making]] · hsp_ranger_maple_model (not imported)

- **What happened:** I added 3D collar, tie, pockets, badge, belt and cuffs on top of Maple's printed Shirt/Pants.
- **Problems the screenshot caught:**
  - `Fabric` material on small parts looks like **knitted yarn**, which is ugly at this scale. Use `SmoothPlastic` for cloth bits; keep Fabric for big surfaces only.
  - SmoothPlastic renders **brighter** than the clothing texture, so the same RGB looks neon. Go about 30% darker than the shirt color (shirt ≈ (96,128,52) → parts (70,94,34), flaps (54,74,26)).
  - Full 3D pocket boxes covered the printed pockets in a different shade. Better: keep the print and add only **raised edges** (flaps, buttons, seams).
  - The new radio would have covered the badge, so I moved the radio up to the shoulder. Plan where every accessory goes on the chest before placing any.
- **Next time:** Build, screenshot, fix colors/materials, screenshot again. Two rounds was enough.

## Brain links
Skills: [[skill_avatar_characters]]
Related: [[d_rigid_accessory_pipeline]] · [[e_layered_clothing_cages]] · [[d_layered_clothing_pipeline]] · [[d_classic_clothing_templates]] · [[d_caging_best_practices]] · [[d_makeup_face_decals]]
