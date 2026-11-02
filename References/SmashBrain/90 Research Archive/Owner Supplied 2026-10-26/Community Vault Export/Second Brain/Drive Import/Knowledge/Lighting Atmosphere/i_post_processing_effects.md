> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-lighting-atmosphere
source: "Google Drive folder 'aihivemind' (brain/lighting_atmosphere), imported 2026-10-23, scrubbed"
---
# Post-Processing Effects
Skills: [[skill_lighting_atmosphere]] (+ [[skill_ui_gui]], [[skill_horror_design]])
Source: `creator-docs/content/en-us/environment/post-processing-effects.md`
- Six effects: Bloom, Blur, ColorCorrection, DepthOfField, SunRays, ColorGrading.
- Parent to `Lighting` = everyone sees it. Parent to `workspace.CurrentCamera` (from a LocalScript) = only that player.
- Per-player use cases: Blur behind open menus; red ColorCorrection `TintColor` at low health; DoF to focus a shop item.
- ColorCorrection knobs: `Brightness`, `Contrast`, `Saturation`, `TintColor` (scales RGB channels).
- Bloom makes light-colored/neon parts glow; too high washes the scene.
- SunRays follow ClockTime; geometry between camera and sun shapes the rays (great through trees).
- ColorGrading `TonemapperPreset`: Default (post-2019 vivid, contrasty) or Retro (pre-2019, flatter). Full retro look = Retro + all lights Brightness <= 1.
- Gotcha: effects may not show in Studio at low Editor Quality Level; set Studio Settings > Rendering > Editor Quality Level to max.
- Pattern: `local blur = Instance.new("BlurEffect"); blur.Size = 12; blur.Parent = workspace.CurrentCamera` on menu open, `blur:Destroy()` on close.
- HSP: desaturate (Saturation -0.3), slight blue tint, low bloom for a cold forest; pulse red tint on monster near.
Related: [[i_lighting_service_props]] · [[atmosphere_properties_visual]] · [[horror_lighting_moods]] · [[c_ui_material_themes]]
