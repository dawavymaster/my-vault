> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# ParticleEmitter Rules and Performance
Skills: [[skill_vfx_particles]] (+ [[skill_optimization]])
Source: `nonlooped/roblox-suite/roblox-vfx/SKILL.md`
- Parent to an Attachment for control; rotate the Attachment to aim. EmissionDirection only works when parented to a part.
- Shape: ShapeStyle Volume vs Surface; ShapeInOut; ShapePartial (disc 1 = rim only, sphere = hemisphere angle).
- Flipbooks: OneShot plays once over Lifetime (explosions); Random + BlendFrames for organic smoke; FlipbookStartRandom for varied static sprites; max 30 fps.
- LightEmission 1 = additive glow, visible in dark (good for horror embers/eyes). LightInfluence 0 + Brightness for self-lit.
- ZOffset layers emitters without moving them.
- Cost = Rate x Size x opacity x overlap (fill rate/overdraw). Shrink covered screen area before cutting Rate. Check Render Overdraw view.
- `Enabled = false` lets live particles finish; `:Clear()` kills them.
- Particles don't replicate one by one: for one-shot bursts, server fires a remote and each client calls `Emit(n)` locally.
- Cull by camera distance: off past ~100-300 studs, half Rate at half distance; use a tagged culling loop, not per-emitter Magnitude every frame.
- Weather: only spawn emitters near the camera, follow it.
- `ContentProvider:PreloadAsync` flipbook textures before first use to stop pop-in.
Related: [[particle_texture_basics]] · [[e_beams_and_particle_shapes]] · [[c_weather_water_vfx]]
