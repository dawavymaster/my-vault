> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-interior-design
source: "Google Drive folder 'aihivemind' (brain/interior_design), imported 2026-10-23, scrubbed"
---
# Indoor Lighting with Props (Cabin / Study)
Skills: [[skill_interior_design]] (+ [[skill_lighting_atmosphere]] [[skill_horror_design]])
Source: `roblox-docs/tutorials/enhancing-indoor-environments`, `roblox-docs/tutorials/lighting-with-props`, `roblox-docs/tutorials/creating-flickering-lights`
- Every light needs a visible source: candle, desk lamp, radio dial, lamp post. Put the Light inside that prop.
- PointLight = round glow (candles, bulbs); SpotLight = cone (desk lamp, street lamp, Angle 30-75); SurfaceLight = flat panel (screens, billboards, TV).
- Point SpotLight/SurfaceLight Face down (Bottom) to pool light on floors/desks.
- Range ~8-12 for props; warm color for lamps, Neon casing material so the bulb looks lit.
- Low Atmosphere density inside; skybox (Bk/Dn/Ft/Lf/Rt/Up) seen through windows sets mood.
- SunRays + TimeOfDay control window light shafts; evening sky = warm orange interiors.
- Flicker: attributes BrightnessCurve (NumberSequence) + LoopDuration (number) drive a script that reads curve over time.
- LightingStyle Realistic gives believable cabin; Soft looks plasticky.
- HSP: ranger station = desk lamp SpotLight, radio SurfaceLight, flickering bulb via curve.
Related: [[lesson_light_brightness_scale]] · [[horror_lighting_moods]] · [[f_sky_sun_dust_motes]]
Used in: hsp_lobby (not imported) · [[lesson_blender_furniture_set]] · [[lesson_string_light_cord]] · [[lesson_wall_backing_and_live_edits]]
Linked from: [[f_neon_signs_laser_beams]] · [[i_light_sources_shadows]]
