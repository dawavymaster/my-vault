> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - visual-ref
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (refs/vfx), imported 2026-10-23, scrubbed"
---
# Particle textures and VFX basics
Skills: [[skill_vfx_particles]]

Back to [[refs_index]] · source: `vfx/` (18 effect folders, mostly asset-pack covers)

- **A small texture set covers most effects:** soft circle / glow, ring (hollow circle), spark star, dirt clumps, smoke puffs, flame frames, light flares, magic sigils, and slash arcs (crescents).
- **Flipbooks** (`fire_8x8`, `explosion_8x8`) = animated sprite sheets. Roblox ParticleEmitter supports flipbooks (`FlipbookLayout` 2x2/4x4/8x8) for fire and explosions.
- **Slash = crescent arc + small sparks + a short trail.** Hit = a star burst + ring + damage number.
- **Magic circle / portal** = a glowing ring + inward particles + a dark centre. Purple and cyan read as magic.
- **Rain that splashes** looks far better than rain that passes through floors. Roblox: rain emitter + a second tiny emitter on the ground, or raycast splash spawns.
- **Smoke:** grey puffs with low opacity, size growing over life, slow rise. Green gas = poison.
- **Style rule:** pixel VFX for pixel games, soft glow for realistic, and thick outlined shapes for cartoon. Don't mix.

Related: [[horror_lighting_moods]] · [[lighting_properties_visual]] · [[horror_ui_extras]]
Linked from: [[a_combat_vfx_pack_catalog]] · [[b_kenney_cc0_ui_packs]] · [[c_hit_impact_vfx]] · [[c_vfx_category_taxonomy]] · [[e_beams_and_particle_shapes]] · [[e_surface_appearance_pbr_maps]] · [[f_particle_recipes_volcano_waterfall]] · [[g_engine_api_visual_refs]] · [[g_layered_clothing_creature_pipeline]] · [[h_edu_particle_beam_recipes]] · [[k_ui_particles_2d]] · [[n_particle_emitter_rules_perf]] · [[survival_forest_scenes]]

Second Brain: Skill - VFX and Particles
