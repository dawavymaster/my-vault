> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-vfx-particles
source: "Google Drive folder 'aihivemind' (brain/vfx_particles), imported 2026-10-23, scrubbed"
---
# Magic Circles, Portals, Shields, Light Pillars
Skills: [[skill_vfx_particles]] (+ [[skill_lighting_atmosphere]])
Source: `previews/vfx-magic/` · `previews/sprite-sheet-effects/11.png` · `previews/vfx-water/07.png, 12.png` · `previews/vfx/05.png`
- Magic circle = flat decal on the ground (rune ring), slow spin (rotate a Part with a SurfaceGui/Decal via tween or CFrame each frame), color glow; inner ring spins opposite way.
- Light pillar: vertical Beam or cylinder with gradient texture, bright at base fading up, plus rising sparkle particles. Good for spawn, checkpoint, loot.
- Portal: swirling disk texture with rotation + dark center, particles sucked inward (negative Speed or Acceleration toward center), ring glow.
- Hex shield: transparent sphere with hex-pattern texture, flashes on hit at the hit point.
- Time/clock magic: clock-face circles in several colors - shows one shape reused in 6 palettes.
- Water rings / ripples: torus or flat ring decal scaling out and fading; good for landing, teleport, water step.
- Always add a PointLight matching the effect color (Brightness 1-3, Range 8-12) so the scene reacts.
- HSP: faint green/blue rune circle or cold light pillar can mark a supernatural spot; keep low Brightness and fog around it.
Related: [[c_vfx_category_taxonomy]] · [[lighting_properties_visual]] · [[horror_lighting_moods]]
Used in: [[lesson_light_brightness_scale]] · [[lesson_string_light_cord]]
