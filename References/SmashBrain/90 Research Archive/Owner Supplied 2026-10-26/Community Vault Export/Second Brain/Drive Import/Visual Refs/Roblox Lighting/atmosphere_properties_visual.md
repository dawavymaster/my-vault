> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - visual-ref
  - topic-lighting-atmosphere
source: "Google Drive folder 'aihivemind' (refs/roblox_lighting), imported 2026-10-23, scrubbed"
---
# Atmosphere properties: what each one does (seen in A/B shots)
Skills: [[skill_lighting_atmosphere]]

Back to [[refs_index]] · source: `roblox-docs/lighting-and-effects/atmosphere`

- **Density:** how much distant stuff fades. Low = far rocks crisp and dark. High = far rocks become pale haze shapes. This is the main "fog" knob for depth.
- **Offset:** fog near vs far. Higher offset pushes the haze out to the horizon and keeps the near ground clear. Use it so the player's area stays readable while the distance fades.
- **Color:** tints the fog. Purple makes the whole scene feel otherworldly; blue-grey = cold night or mist.
- **Decay:** the colour of the fog *away* from the sun (e.g. red or pink sky on the far side). Gives a two-tone sky.
- **Glare:** sun bloom/glow around the sun. Higher = washed-out sunny feel.
- **Haze:** the thickness of the haze colour layer near the horizon. High haze = dusty or smoggy, flat sky.
- **Forest night recipe (guess, to test):** Density 0.4–0.5, Offset 0.1–0.25, Color dark blue-grey, Decay darker blue, Glare 0, Haze 1–2.

Related: [[lighting_properties_visual]] · [[horror_lighting_moods]] · hsp_forest (not imported) · hsp_lobby (not imported)
Used in: [[lesson_light_brightness_scale]]
Linked from: [[c_weather_water_vfx]] · [[e_clouds_skybox_wind]] · [[f_sky_sun_dust_motes]] · [[i_post_processing_effects]] · [[n_lighting_safe_value_ranges]]

Second Brain: Skill - Map Building
