> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# Weather and Water VFX
Skills: [[skill_vfx_particles]] (+ [[skill_lighting_atmosphere]] · [[skill_horror_design]])
Source: `previews/vfx-weather/` · `previews/vfx-water/` · `previews/effects-lightning/10.png`
- Weather pack standard set: rain, snow, fog, storm (rain + lightning), clouds, ash, wind, falling leaves.
- Rain in Roblox: ParticleEmitter on a big invisible Part that follows the camera ~20 studs above; long thin texture, LockedToPart off, Speed 60-80, add splash ripple emitters on ground near player only.
- Rain sells with: puddle ripples, wet darker ground, streetlight glow halos through rain, distant lightning flash (Lighting brightness pulse 0.1 s + delayed thunder).
- Snow: slow Speed 2-5, SpreadAngle wide, RotSpeed random, flakes bright against dark night; blizzard = more Rate + sideways Acceleration.
- Wind: thin white streak particles + leaves with Drag and sideways Acceleration; sells motion without moving trees.
- Night falling leaves with moon backdrop = calm autumn mood; good forest filler.
- Water set: splash, surface foam, waves, waterfall sheet + mist at the base, drips, bubbles. Waterfall = scrolling texture on mesh + mist ParticleEmitter + sound.
- Seamless loops are required for ambient weather; one-shot only for splashes.
- HSP: fog + slow drifting dust/ash + occasional leaves; rain as a scripted scare-night event with lightning reveals.
Related: [[atmosphere_properties_visual]] · [[survival_forest_scenes]] · [[c_vfx_category_taxonomy]] · [[horror_lighting_moods]]
Linked from: [[n_particle_emitter_rules_perf]]
