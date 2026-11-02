> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: hair from ellipsoids, not blocks or balls

Back to [[Drive Import Home]] · see [[model_making]] · hsp_ranger_maple_model (not imported)

- **What happened:** User said Maple's hair looked like blocks, her ponytail was just spheres, and her hat "isn't even a hat, it's a circle".
- **Hat cause:** My `BrimEdge` was a Cylinder with a plain `CFrame.new()`. A Cylinder's axis is the part's **X**, so it stood up as a big vertical disc behind her head. A flat brim needs the axis pointing up: copy the base brim's CFrame/Orientation (here `-4, -90, 90`).
- **Hair fix:** A Part + `SpecialMesh` with `MeshType = Sphere` stretches to **any** size (a Ball shape stays round). Ellipsoids give soft hair volume:
  - Cap under the hat, back fall to the nape, thin side falls hugging the head (z 0.2), small tufts + tips by the face, side-swept bangs over the forehead.
- **Ponytail:** a few big balls = "sausage links". Use **many (~9) overlapping segments** with even taper (0.44 → 0.18), small steps (0.2), gentle curve and rotation. That reads as one smooth tail.
- **Next time:** Check every Cylinder's axis. Build soft/organic shapes (hair, cloth folds, food, leaves) from stretched SpecialMesh spheres. Screenshot from the **side** too, because the front hid the ugly ponytail.

## Brain links
Skills: [[skill_avatar_characters]]
Related: [[e_animation_editor_curves_ik]] · [[d_makeup_face_decals]] · [[d_caging_best_practices]] · [[g_layered_clothing_creature_pipeline]] · [[e_layered_clothing_cages]] · [[e_blender_fbx_export_roblox]]
Linked from: [[lesson_parts_vs_blender]]
