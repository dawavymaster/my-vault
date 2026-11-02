> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# Hit, Impact and Explosion VFX
Skills: [[skill_vfx_particles]] (+ [[skill_combat]] · [[skill_animation]])
Source: `previews/vfx-hit/` · `previews/effects-impact/` · `previews/effects-explosions/` · `previews/effects-lightning/` · `previews/vfx-fire/`
- Hit spark = 3 layers: 1-frame white core flash, star/spike burst (4-8 spikes), tiny sparks flying out. Total life 0.15-0.3 s.
- First frame is the biggest and brightest, then shrinks/fades fast. Use Size NumberSequence big->0 and Transparency 0->1.
- Color by element: physical white/yellow, fire orange, ice cyan, poison green, dark magenta, blood red (blood packs: small red bursts + droplets).
- Slash arc: crescent texture, Orientation VelocityPerpendicular or a Beam/Trail on the weapon; 2-3 frames is enough.
- Explosion order: flash -> fireball ball -> smoke ring/mushroom -> embers + debris. Stagger emitters by 0.05-0.1 s.
- Stylized (toon) explosions use flat 2-3 color shapes with hard edges; read better at distance than realistic smoke.
- Lightning: jagged bolt (Beam with segments or 3-4 random Attachment points re-rolled each 0.05 s), bright core + colored glow, ground hit ring + sparks.
- Muzzle flash: 1-2 frames only, random rotation each shot, plus PointLight blip 0.05 s.
- Pair each hit with: camera shake small, hit-stop 0.03-0.06 s, impact sound.
- HSP: use muted versions (dust burst, wood splinters) for flashlight/axe hits, no bright stars.
Related: [[c_vfx_category_taxonomy]] · [[particle_texture_basics]] · [[c_combat_animation_sets]]
Linked from: [[c_bars_combat_log_results]] · [[c_sfx_library_taxonomy]] · [[i_trails_setup]] · [[l_undead_spawn_ghost_fx]]
