> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-lighting-atmosphere
source: "Google Drive folder 'aihivemind' (brain/lighting_atmosphere), imported 2026-10-23, scrubbed"
---
# Lighting Safe Value Ranges
Skills: [[skill_lighting_atmosphere]] (+ [[skill_horror_design]] [[skill_optimization]])
Source: `TabooHarmony/roblox-brain/skills/gameplay/roblox-lighting/SKILL.md`
- Lighting.Brightness default 2; above ~3 washes out. Never fully black Ambient (flat, unreadable); keep a dim tint like (20,20,30) for night.
- Atmosphere Density keep under 0.5 (higher = soup); Offset raises fog band; Color = near fog, Decay = horizon tint; Glare/Haze 0-10.
- Max 2-3 post effects. Bloom Threshold >0.7 so only bright stuff glows. ColorCorrection Saturation slightly negative for horror.
- Lighting Technology/quality is Studio-only, not script-writable.
- Shadow-casting local lights: keep ~4-6 visible; set `Shadows = false` on most PointLights. Neon material = free glow.
- Day/night: advance `ClockTime += dt/60 * 24/minutesPerDay`, wrap at 24.
- Zone moods: tween Atmosphere + ColorCorrection when entering areas instead of swapping instantly.
Related: [[lesson_light_brightness_scale]] · [[horror_lighting_moods]] · [[atmosphere_properties_visual]] · [[lighting_properties_visual]]
