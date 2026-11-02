> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# Particle Recipes: Volcano, Waterfall, Explosion
Skills: [[skill_vfx_particles]]
Source: `roblox-docs/tutorials/creating-volcanoes`, `roblox-docs/tutorials/creating-waterfalls`, `roblox-docs/tutorials/custom-particle-effects`, `roblox-docs/tutorials/basic-particle-effects`, `roblox-docs/tutorials/using-particles-for-explosions`
- Build effects from layers, each its own emitter: core, splash, mist, foam, embers, ripples, rainbow.
- Flipbook textures (grid of frames) for splashes; soft blurred blob for embers/mist; smoke cloud for plumes.
- Size curves: grow over life for smoke/mist; rise-then-fall for splashes; flat for ripples.
- Transparency curves: start opaque, fade out at end (or fade in + out V/U shape) to avoid popping.
- ColorSequence: lava red->orange; plume dark->orange->grey; waterfall light blue->white (120,192,250).
- Squash curve stretches particles (falling water streaks).
- Basics: Lifetime 0.5-1, Rate ~7-20, Speed 2-3, SpreadAngle 180,180 for burst all-round.
- Explosions: Rate 0 and call ParticleEmitter:Emit(n) from script for one-shot bursts.
- Lava: Neon orange part (215,115,60) + Kill script on touch.
- Use the property "..." button to open the curve editors.
Related: [[particle_texture_basics]] · [[f_sky_sun_dust_motes]]
Linked from: [[f_neon_signs_laser_beams]]
