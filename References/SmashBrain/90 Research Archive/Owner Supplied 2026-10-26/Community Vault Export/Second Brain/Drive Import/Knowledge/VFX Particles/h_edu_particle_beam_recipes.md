> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# Particle and Beam Recipes from Roblox Edu Lessons
Skills: [[skill_vfx_particles]] (+ [[skill_education_tutorials]])
Source: `roblox-docs/education/build-it-play-it-mansion-of-wonder/*`
- Explosion burst: ParticleEmitter Enabled = false, then :Emit(n) from script. Color 210,138,0 (orange), Size 1-3, Rate 250, Lifetime 1, Speed 35, SpreadAngle 135,135, Rotation 0-30, RotSpeed 0-6, EmissionDirection Top.
- LightEmission 0 = flat/opaque look, 0.5 = soft glow, 1.0 = bright additive bloom (use on dark scenes).
- Sparkler: Brightness 1, LightEmission 0.8, Orientation FacingCamera, Size 0.35, color gradient (ColorSequence purple->cyan->yellow) for rainbow sparks.
- Blaster shot: Color 202,210,20, star/sparkle texture, Lifetime 5-10 on Burst emitter.
- Starter texture set: star, spark, smoke, circle, swirl, trace, scratch, flame, portal ring - swap Texture to restyle the same emitter.
- Guide beam to objective: Beam with Attachment0 on player (PlayerAttachment), Attachment1 on goal, FaceCamera = true (else it looks flat/edge-on), Segments 10, Width 1, CurveSize 0.
- Move the beam's Attachment1 to the next goal as tutorial steps progress (TutorialManager pattern).
- HSP: use a faint beam (low Width, LightEmission 1) as a "spirit trail" hint to the next note.
Related: [[particle_texture_basics]] · [[h_quest_onboarding_design]] · [[h_edu_series_map]]
Linked from: [[i_trails_setup]]
