> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: Roblox catalog item → world prop

Back to [[Drive Import Home]] · see hsp_lobby (not imported) · [[model_making]]

- **Task:** add the "Sinister Pumpkin" catalog item (asset 5681119328) with a white light shining from inside.
- **How:** `insert_asset(assetId)` — it gives an **Accessory** with a `Handle`. To make it a prop: delete the Handle's Attachments/Welds, rename it, **Anchored = true**, parent it to `Props`, destroy the Accessory wrapper. Handle is a 2×2×2 Part with a SpecialMesh.
- **Light from inside:** a PointLight in the Handle (white, Brightness 2.5, Range 14) with **Shadows = false**. With shadows on, the mesh shell blocks its own light.
- **Placing on a floor under a roof:** raycasting down from high up hit the `PorchRoof`. Start the ray just above the floor (door bottom + 2) instead.
- **Facing:** `CFrame.lookAt(p, p + outwardDir)`. The accessory's front is its LookVector. Cabin outside = +X.
- For a real catalog item, insert it by ID. Don't rebuild it by hand from screenshots.

## Brain links
Skills: [[skill_building_parts]]
Related: [[f_import_collision_materials]] · [[e_cframe_positioning_patterns]] · [[f_neon_signs_laser_beams]] · [[f_constraints_doors_elevators]] · [[e_material_variants_physical_props]] · [[e_assemblies_constraints_collisions]]
Linked from: [[d_rigid_accessory_pipeline]] · [[e_layered_clothing_cages]] · [[lesson_mesh_clone_on_many]]
