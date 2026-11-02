> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-lighting-atmosphere
source: "Google Drive folder 'aihivemind' (brain/lighting_atmosphere), imported 2026-10-23, scrubbed"
---
# Lighting Service Core Properties
Skills: [[skill_lighting_atmosphere]] (+ [[skill_horror_design]], [[skill_map_building]])
Source: `creator-docs/content/en-us/environment/lighting.md`
- 5 groups on `Lighting`: Color, Intensity, Shadows, Appearance, Environment.
- `Ambient` tints everything (indoor + outdoor); `OutdoorAmbient` tints only sky-exposed areas. Indoor rooms ignore OutdoorAmbient, so use it for time-of-day mood.
- `ColorShift_Top` tints sun-facing faces; `ColorShift_Bottom` tints faces turned away (good for bounce-light color).
- `Brightness` = sun strength (doc examples 0.5 / 1.5 / 3.75). `ExposureCompensation` = camera exposure (-1 darker, +1.25 brighter); easy global night/day knob.
- `LightingStyle` (new, Properties window only, not scriptable at runtime): `Realistic` = best shadows/lights; `Soft` = flat retro look.
- `ShadowSoftness` 0 (hard) to 1 (soft) only works with LightingStyle=Realistic. `GlobalShadows` off kills all sun shadows.
- `PrioritizeLightingQuality` true = keep shadows/shaders near camera on low devices; false = keep view distance.
- `ClockTime` (0-24 number) and `TimeOfDay` ("17:00:00" string) are linked; neither moves on its own, script it for day cycles.
- `GeographicLatitude` moves sun/moon path without changing ClockTime.
- `EnvironmentDiffuseScale` (0-1) = ambient light from sky; `EnvironmentSpecularScale` near 1 makes metal/smooth surfaces reflect sky.
- HSP horror night: ClockTime ~0-2, low Brightness, cold blue OutdoorAmbient, Realistic style, ShadowSoftness ~0.3, ExposureCompensation slightly negative.
Related: [[lighting_properties_visual]] · [[horror_lighting_moods]] · [[i_post_processing_effects]] · [[i_light_sources_shadows]] · [[lesson_light_brightness_scale]]
