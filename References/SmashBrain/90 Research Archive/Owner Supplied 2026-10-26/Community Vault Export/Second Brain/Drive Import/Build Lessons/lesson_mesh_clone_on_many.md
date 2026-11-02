> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: put one mesh prop on many spots (pumpkin string lights)

Back to [[Drive Import Home]] · see [[lesson_catalog_accessory_as_prop]] · hsp_lobby (not imported)

- **Task:** put the Sinister Pumpkin on every cabin string light (23 `StringBulb`), sized to fit, lit from inside.
- **Scale a SpecialMesh prop:** set `Size` *and* `SpecialMesh.Scale *= newSize / oldSize`. The mesh doesn't follow Size on its own.
- **Per bulb:** clone the template, remove its light, size 0.62 (bulb is 0.32, so the pumpkin covers it), no collide/query/shadow, center on the bulb, face outward (`lookAt` along the station center → bulb direction, flattened on Y), parent it to the bulb. Hide the bulb (Transparency 1), turn its PointLight white with no shadows. Set the `FarGlow` dot to pumpkin orange so it still shows from far.
- Removed the original porch pumpkin. It was only the template.
- **Next time:** 23 small lights with no shadows is cheap. Shadows on many PointLights costs a lot.

## Brain links
Skills: [[skill_building_parts]] · [[skill_optimization]]
Related: [[g_streaming_slim_lod]] · [[g_perf_case_study_patterns]] · [[g_microprofiler_workflow]] · [[f_neon_signs_laser_beams]] · [[f_modular_kit_trim_sheets]] · [[f_import_collision_materials]]
Linked from: [[e_mesh_import_fidelity_lod]] · [[lesson_light_brightness_scale]] · [[lesson_string_light_cord]]
