> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# VFX Category Checklist (what a game needs)
Skills: [[skill_vfx_particles]] (+ [[skill_combat]] · [[skill_game_design]])
Source: `previews/sprite-sheet-effects/05,06,08,10,12.png` · `previews/vfx/` · `previews/effects-explosions/` · `previews/vfx-weather/07.png`
- Pro packs split VFX into 5 families; use as a checklist:
- Plume (ground/air): dust, smoke, debris, fog, sparks, sand, snow puffs. Footstep dust, landing poof.
- Scorch (fire): explosions, fireballs, ground fire, torches, muzzle flash, jets, embers, burn.
- Cleave (melee): slashes, impacts, blocks, blunt, pierce, crits, stagger, trails.
- Deluge (water): splashes, surfaces, waves, falls, underwater bubbles, drips, foam, floods.
- Fanfare (reward): pickups, level-up, heal/shield, buffs, confetti, UI sparkle, loot, combo.
- Common size: 256px RGBA flipbook sheets. Roblox: ParticleEmitter FlipbookLayout Grid4x4/8x8, FlipbookMode OneShot for bursts, Loop for fire/smoke; flipbook texture must be 1024x1024 max.
- Elemental sets (holy gold, dark purple, ice cyan, acid green, wood brown) reuse one motion with a new color + shape; make one emitter and swap Color/Texture.
- Emote/environment mini FX (angry vein, lightbulb, heart, sweat drop) sell NPC mood cheaply: BillboardGui + 4-frame flipbook.
- HSP: priority = Plume (fog, dust, embers), small Scorch (campfire, flashlight sparks), almost no Fanfare.
Related: [[particle_texture_basics]] · [[c_hit_impact_vfx]] · [[c_magic_portal_vfx]] · [[c_weather_water_vfx]]
Linked from: [[c_reward_celebration_vfx]]
