> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# Beams and ParticleEmitter Shapes/Flipbooks
Skills: [[skill_vfx_particles]] (+ [[skill_lighting_atmosphere]])
Source: `roblox-docs/lighting-and-effects/beam`, `roblox-docs/lighting-and-effects/particle-emitter`
- Beam draws a textured strip between Attachment0 and Attachment1 (both parented in parts); rotating attachments twists the strip.
- Beam props: Texture (tiles along length, TextureLength/TextureMode/TextureSpeed for scrolling), Color as ColorSequence (red->blue gradient), Transparency NumberSequence (fade ends).
- CurveSize0/CurveSize1 bend it into an arc (ropes, lightning, magic arcs); Width0/Width1 make it taper (cone/light shaft).
- Use Beams for light shafts through trees, laser, tether, flashlight cone (LightEmission 1, faint transparency).
- ParticleEmitter `Shape`: Box, Sphere, Cylinder, Disc; `ShapeInOut` Outward/Inward/InAndOut; `ShapeStyle` Volume vs Surface.
- `ShapePartial` 0-1 emits only on part of surface (Disc 0.1 = thin ring, cylinder 0 = cone-like spray).
- Color uses ColorSequence for gradient fades (fire red->yellow); Texture swaps the sprite.
- Flipbooks: grid sheet (e.g. 8x8 explosion) + `FlipbookLayout` Grid8x8, `FlipbookMode` OneShot/Loop/PingPong/Random, FlipbookFramerate.
- HSP: fog/firefly emitters with Box shape volume over forest; campfire with Disc shape + flipbook flame.
Related: [[particle_texture_basics]] · [[e_clouds_skybox_wind]] · [[horror_lighting_moods]]
Linked from: [[i_trails_setup]] · [[n_particle_emitter_rules_perf]]
