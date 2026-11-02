> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Global Lighting

> [!warning] Checked 2026-10-22
> [Global lighting](https://create.roblox.com/docs/environment/lighting). This page documents `LightingStyle`, not `Lighting.Technology`. [[Lighting Technologies]] still describes Voxel, ShadowMap, and Future. Confirm which property your place is using in Studio before you treat either note as the only switch.

`LightingStyle` Realistic is the advanced lighting and shadows. Soft is the flat retro look. `ShadowSoftness` runs from 0 (hard) to 1 (soft) and only applies when the style is Realistic.

`PrioritizeLightingQuality` true keeps shadows and shaders as quality drops, and gives up view distance first. False keeps view distance and gives up lighting quality first.

`Ambient` tints the whole place, indoors and outdoors. `OutdoorAmbient` tints outdoors only. `ColorShift_Top` tints surfaces facing the sun or moon. `ColorShift_Bottom` tints surfaces facing away.

`Brightness` is illumination intensity. `ExposureCompensation` is how much light reaches the camera. `GlobalShadows` turns shadows on or off.

`ClockTime` is hours from 0 to 24. `TimeOfDay` is the same moment as a 24-hour string. Changing one changes the other. Neither follows the real clock unless a script moves it.

`GeographicLatitude` moves the sun and moon. It does not change `ClockTime`.

## Links
[[Lighting Technologies]] · Camera · [[Light Objects PointLight SpotLight SurfaceLight]] · [[Atmosphere Object]] · [[Building and Physics]]
