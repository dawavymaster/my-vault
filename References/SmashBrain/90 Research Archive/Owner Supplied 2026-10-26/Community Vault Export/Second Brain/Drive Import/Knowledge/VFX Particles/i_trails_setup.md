> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# Trail Objects Setup
Skills: [[skill_vfx_particles]] (+ [[skill_combat]], [[skill_animation]])
Source: `creator-docs/content/en-us/effects/trails.md`
- A Trail draws between `Attachment0` and `Attachment1` as they move; the gap between attachments = trail width.
- Build: put 2 Attachments + 1 Trail in the part, assign both attachment props (must be different), offset attachments with Move tool.
- Remove an attachment and the trail stops rendering.
- `Lifetime` (seconds): shorter = shorter, snappier trail.
- `Color` (ColorSequence) and `Transparency` (NumberSequence 0 opaque to 1 clear) vary across lifetime; fade tail to 1.
- `TextureMode`: Stretch (texture repeats TextureLength times over whole trail, shrinks when stopped); Wrap (tiles every TextureLength studs, stays fixed to attachments); Static (stamps in place until lifetime ends - footprints, tire tracks).
- `FaceCamera=true` keeps the 2D ribbon visible from any angle (projectiles, magic orbs).
- View > Show Constraint Details shows attachments while tuning.
- Check trails on lowest and highest Editor Quality Level; quality changes by device.
- Sword slash: attachments at blade base and tip, Lifetime 0.15-0.25, white to transparent; enable only during swing.
Related: [[c_hit_impact_vfx]] · [[e_beams_and_particle_shapes]] · [[a_combat_animation_juice]] · [[h_edu_particle_beam_recipes]]
