> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-lighting-atmosphere
source: "Google Drive folder 'aihivemind' (brain/lighting_atmosphere), imported 2026-10-23, scrubbed"
---
# Local Light Sources (Point, Spot, Surface)
Skills: [[skill_lighting_atmosphere]] (+ [[skill_interior_design]], [[skill_vfx_particles]])
Source: `creator-docs/content/en-us/effects/light-sources.md`
- PointLight = sphere glow (bulbs, torches, fireballs). Put it in an `Attachment` for an exact emit point, or in a part.
- SpotLight = cone (flashlights, street lamps, headlights). Set `Face` for direction, `Angle` up to 180 (half sphere), `Range` in studs.
- SurfaceLight = light from a whole part face (screens, signs, fluorescent panels). `Angle` 0 = straight out, 180 = spreads sideways.
- Shared `Light` props: `Color`, `Brightness`, `Shadows`, `Range` (max 60 studs).
- Brightness never grows the lit area; only `Range` does. Raise range, not brightness, to light a room.
- `Shadows=true` makes the light cast shadows; costs perf, use only on key lights.
- Studio tip: Studio Settings > Show Light Guides draws the cone/sphere so you can aim lights.
- Flashlight pattern: SpotLight in an Attachment on the head/tool, Angle ~45-60, Range 40-60, Shadows on.
- HSP: lantern = PointLight Range 12-16 warm orange; ranger station fluorescent = SurfaceLight on ceiling panel.
Related: [[f_indoor_light_props]] · [[i_lighting_service_props]] · [[f_neon_signs_laser_beams]] · [[lesson_light_brightness_scale]]
