> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# Neon Signs and Laser Beams
Skills: [[skill_vfx_particles]] (+ [[skill_lighting_atmosphere]] [[skill_building_parts]])
Source: `roblox-docs/tutorials/creating-neon-signs`, `roblox-docs/tutorials/laser-traps-with-beams`
- Neon border: dark backboard + Neon part, then subtract an inner NegatePart to leave a frame.
- Neon text sign: Neon material meshes/parts; glow stronger in dark scenes (bloom).
- Add a SurfaceLight/PointLight behind sign so it actually lights the surroundings.
- Beam: two Attachments + Beam object; move attachments to set length.
- Laser trap: invisible collision box along the beam with Touched damage; toggle beam + box together on a timer.
- HSP: flickering neon "OPEN"/exit sign at ranger station.
Related: [[f_indoor_light_props]] · [[f_particle_recipes_volcano_waterfall]]
Used in: hsp_lobby (not imported) · [[lesson_catalog_accessory_as_prop]] · [[lesson_match_log_rows]] · [[lesson_mesh_clone_on_many]] · [[lesson_window_needs_hole]]
Linked from: [[i_light_sources_shadows]] · [[m_emergency_light_patterns]]
