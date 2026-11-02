> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-lighting-atmosphere
source: "Google Drive folder 'aihivemind' (brain/lighting_atmosphere), imported 2026-10-23, scrubbed"
---
# Dynamic Clouds, Skybox Faces and Wind
Skills: [[skill_lighting_atmosphere]] (+ [[skill_map_building]])
Source: `roblox-docs/lighting-and-effects/clouds`, `skybox`, `aero-fluid-dynamics`
- Clouds object goes in Terrain (Workspace.Terrain); props: Cover (0-1 sky coverage), Density (0-1 thickness/darkness), Color (tint, e.g. pink sunset).
- Low Cover + low Density = scattered wisps; high Cover + Density = overcast heavy storm sky.
- Clouds react to Lighting ClockTime/sun color, so sunset looks follow automatically.
- Sky (in Lighting) needs 6 face images: SkyboxUp, SkyboxDn, SkyboxLf, SkyboxRt, SkyboxFt, SkyboxBk - laid out as an unfolded cube cross; seams must match.
- Also set CelestialBodiesShown, SunTextureId/MoonTextureId, StarCount for night.
- Wind: Workspace.GlobalWind (Vector3) drives terrain grass sway, clouds and particles with `WindAffectsDrift`; set via Wind Direction widget (speed in studs/sec).
- HSP: night forest = high cloud Cover ~0.8, Density ~0.6, dark blue-gray Color, low GlobalWind for creepy stillness, gusts scripted for events.
Related: [[atmosphere_properties_visual]] · [[lighting_properties_visual]] · [[horror_lighting_moods]] · [[e_beams_and_particle_shapes]]
