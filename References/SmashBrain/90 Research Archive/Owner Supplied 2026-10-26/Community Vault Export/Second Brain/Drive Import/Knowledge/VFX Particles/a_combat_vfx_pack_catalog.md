> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# Combat and Magic VFX Catalog (what packs contain)
Skills: [[skill_vfx_particles]] (+ [[skill_combat]], [[skill_animation]])
Source: `vfx/*` (01-hit-spark … 36-cartoon-vfx-spritesheets), `animations/19-punch-combo`, `animations/29-dash-and-slide`
- Standard combat set: slashes (crescent arcs), hits/sparks (star burst), projectiles, smoke puffs, damage numbers. Build these first.
- Slash arc: crescent white-to-cyan texture on a Beam or ParticleEmitter with LockedToPart=true, lifetime 0.15-0.25s, fade Transparency 0→1.
- Hit spark: 4-8 point star + white flash, 1 burst (Emitter:Emit(1-3)), Size 2→0, LightEmission=1, lifetime 0.1-0.2s.
- Magic circle: purple ring with dotted orbit particles on the ground (flat Part + Decal or Attachment emitter with Orientation=VelocityPerpendicular), slow rotate.
- Portal/black hole: glowing ring + swirl; Rotation + RotSpeed on particles, dark core, purple #8A4DFF glow.
- Aura/power-up: flame flipbook around body, emitters on torso attachment, ZOffset behind character, color by tier.
- Speed lines: radial white streaks on screen (ImageLabel overlay, quick flash) for dash; or Trail on limbs.
- Anime impact frame: 1-3 frames of inverted/black-white screen + speed lines at the hit (see hit-stop note).
- Damage numbers: BillboardGui text pop, scale 1.4→1, rise 2 studs, fade 0.6s; crits yellow/bigger.
- Use Flipbook textures (ParticleEmitter.FlipbookLayout 4x4/8x8) for sprite-sheet packs; keep sheets ≤1024px.
- Smoke/explosion: soft cloud texture, Size grows, Transparency NumberSequence 0.3→1, Drag 3-5.
- Rain with collisions: Roblox emitters don't collide; fake splashes with a second emitter on ground or raycast spawn.
- HSP: use smoke, dust motes, rain/snow and ember-like particles; skip bright anime auras.
Related: [[particle_texture_basics]] · [[a_combat_animation_juice]] · [[a_cutscene_and_dialogue_refs]]
Linked from: [[a_sfx_library_categories]]
