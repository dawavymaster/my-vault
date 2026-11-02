> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-lighting-atmosphere
source: "Google Drive folder 'aihivemind' (brain/lighting_atmosphere), imported 2026-10-23, scrubbed"
---
# Outdoor Lighting: Sun, Atmosphere, Flare, Dust
Skills: [[skill_lighting_atmosphere]] (+ [[skill_vfx_particles]])
Source: `roblox-docs/tutorials/core-building-and-scripting`
- Compare default vs custom: adjust Lighting sun position (ClockTime/GeographicLatitude) to get long shadows.
- Atmosphere Density/Offset/Color/Haze give depth; AirParticleDensity adds subtle in-air specks.
- LightingStyle Realistic = crisp shadows; Soft = flatter, gentler (good for stylized).
- Shadows: custom settings make interiors read darker and moodier vs flat default.
- Flare/goal beacon: ParticleEmitter with radial texture + PointLight inside, Size and Transparency NumberSequences pulsing.
- Dust motes: tiny particles, low rate, Size curve small, Transparency fade in/out - sells air volume in sunbeams.
- Coins: gold mesh + spin script; visible landmarks guide the player through the course.
- HSP: dust motes in cabin beams, cold fog Atmosphere for forest.
Related: [[atmosphere_properties_visual]] · [[lighting_properties_visual]] · [[f_indoor_light_props]]
Used in: [[lesson_light_brightness_scale]]
Linked from: [[f_particle_recipes_volcano_waterfall]] · [[f_polish_pass_environment]]
