> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - visual-ref
  - topic-lighting-atmosphere
source: "Google Drive folder 'aihivemind' (refs/roblox_lighting), imported 2026-10-23, scrubbed"
---
# Lighting service properties: visual effects
Skills: [[skill_lighting_atmosphere]]

Back to [[refs_index]] · source: `roblox-docs/lighting-and-effects/lighting-properties`, `light-sources`, `post-processing`

- **Ambient** tints the shadowed areas (indoors + shade). 0,0,0 = deep true shadows. Orange or purple ambient tints every shadow. Keep it dark for horror.
- **OutdoorAmbient** tints outdoor shade: blue = cool day, orange = warm sunset. Low values give stronger contrast.
- **Brightness** = sun strength. 0.5 = dim, moody; 3.75 = harsh, bleached.
- **ColorShift_Top** = the colour of sun-lit surfaces (blue = moonlight look, orange = sunset glow).
- **EnvironmentDiffuseScale / EnvironmentSpecularScale** at 1 lets the sky light and reflect into scenes. At 0, interiors go flat and dark. Use 1 for realistic interiors with neon signs.
- **ExposureCompensation** works like a camera's exposure: -1 = darker night, +1.25 = bright and blown out. A quick global mood knob.
- **ShadowSoftness 0** = crisp, long hard shadows (sunset drama). **1** = soft blurry shadows.
- **TimeOfDay:** 6.3 = sunrise glow, 17 = warm late afternoon, 0 = night.
- **LightingStyle Realistic vs Soft:** Realistic gives stronger local light pools and shadows from candles/lamps. Use it for cosy interiors.
- **Lights:** `Shadows = true` on a PointLight/SpotLight adds real shadow shapes (big quality jump). SpotLight Angle 30 = tight pool; 75 = wide spread. PointLight Range 8 vs 12 changes the pool size a lot. SurfaceLight on a sign/window face casts light out of it.
- **Post:**
  - Bloom makes bright lamps and windows glow (use with low threshold at night).
  - ColorCorrection can push a warmer or more saturated grade.
  - DepthOfField blurs the background behind the focus. Great for menus/lobby cameras, not for gameplay.
  - Blur is for menus.

Related: [[atmosphere_properties_visual]] · [[horror_lighting_moods]] · [[lesson_light_brightness_scale]] · [[lesson_string_light_cord]] · hsp_lobby (not imported)
Linked from: [[c_magic_portal_vfx]] · [[e_clouds_skybox_wind]] · [[f_sky_sun_dust_motes]] · [[i_lighting_service_props]] · [[n_lighting_safe_value_ranges]] · [[particle_texture_basics]]

Second Brain: Skill - Map Building
