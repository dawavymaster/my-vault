> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-map-building
source: "Google Drive folder 'aihivemind' (brain/map_building), imported 2026-10-23, scrubbed"
---
# Environment Polish Pass Order
Skills: [[skill_map_building]] (+ [[skill_lighting_atmosphere]] [[skill_terrain]])
Source: `roblox-docs/tutorials/environmental-art-curriculum/Section4`, `roblox-docs/tutorials/core-building-and-scripting`
- Swap greybox for art in order: floors -> columns -> walls/doors -> ceiling/skylights -> roof -> towers -> trim -> planters.
- Floors: different textures for indoor vs outdoor space so players read zones.
- Planters/props: add plant meshes and soil top to break hard architecture lines.
- Surround the playable area with terrain (cliffs, water) so the map feels placed, not floating.
- Background clouds via Terrain > Clouds; foreground cloud/dust particles add depth.
- Global lighting first (sun, ambient), then local lights (neon strips, glow panels) for color accents.
- Asset library workflow: build greybox, then replace each placeholder with sea stacks, mountains, platform meshes.
- Stack and scale one rock/mountain mesh many times instead of many unique meshes.
- HSP: same order for the lobby - ground, cabin shell, interior, then fog/lights.
Related: [[f_greybox_level_layout]] · [[f_sky_sun_dust_motes]] · [[survival_forest_scenes]]
Used in: hsp_lobby (not imported) · [[lesson_lobby_composition_rejected]] · [[lesson_raise_terrain]]
Linked from: [[f_terrain_editor_tools]]
