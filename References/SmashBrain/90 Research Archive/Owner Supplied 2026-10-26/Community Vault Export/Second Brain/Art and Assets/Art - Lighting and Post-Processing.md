> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, art-assets, guide]
created: 2026-10-23
---
# Art - Lighting and Post-Processing

**Use this for:** setting a game's mood with the `Lighting` service, `Atmosphere`, local lights and post-processing effects.

Back to [[Art and Assets Home]] · Related: Skill - Map Building · Extras - Lighting Atmosphere · skill_lighting_atmosphere · lesson_light_brightness_scale

> [!warning] "Future" lighting changed
> `Lighting.Technology` (Voxel / ShadowMap / **Future**) is now marked **Deprecated** in the API reference. It has been replaced by **`Lighting.LightingStyle`** plus **`Lighting.PrioritizeLightingQuality`**. The `Future` enum value still exists ("the most advanced technology for high-fidelity lighting and shadows"), but new work should set LightingStyle instead. Older tutorials that say "set Technology to Future" are out of date.

## Lighting service: key properties
| Group | Property | What it does |
|---|---|---|
| Appearance | `LightingStyle` | `Realistic` (most advanced lights and shadows) or `Soft` (flat, retro Roblox look) |
| Appearance | `PrioritizeLightingQuality` | `true` = on low settings, keep shadows and shaders up close; `false` = keep view distance |
| Color | `Ambient` | Tint everywhere (indoors and out) |
| Color | `OutdoorAmbient` | Tint outdoors only (warm at sunrise and sunset, cool at night) |
| Color | `ColorShift_Top` / `_Bottom` | Tint on surfaces facing toward / away from the sun |
| Intensity | `Brightness`, `ExposureCompensation` | Light strength / camera exposure |
| Shadows | `GlobalShadows`, `ShadowSoftness` (0 hard → 1 soft) | ShadowSoftness only works with `LightingStyle = Realistic` |
| Environment | `ClockTime` (0–24) / `TimeOfDay` (string) | Linked to each other. Only changes if a script changes it |
| Environment | `GeographicLatitude` | Moves the sun and moon path, not the clock |
| Environment | `EnvironmentDiffuseScale` / `EnvironmentSpecularScale` | Ambient / reflected light taken from the sky. Specular near 1 makes metal look realistic |

## Atmosphere (child of Lighting)
- `Density`: more = thicker air, hides far objects (and the sky seen through them).
- `Offset`: higher = horizon silhouette; lower = distance fades into the sky. Balance it against Density.
- `Haze` + `Color`: mood tint (smoggy, foggy). `Glare` needs `Haze > 0`. `Decay` needs both Haze and Glare > 0.

## Local lights
- `PointLight` (radius = `Range`, in studs). `SpotLight` (`Angle` up to **180**, `Face`). `SurfaceLight` (`Face`, `Angle` 0–180).
- Put Point/Spot lights in an **Attachment** for precise placement.
- More `Brightness` does **not** light a bigger area. Raise `Range` for that.
- Turn on **Show Light Guides** in Studio Settings to see light cones.

## Post-processing effects (in Lighting = everyone sees them; in Camera = one player)
- `BloomEffect` (glow on bright things), `BlurEffect` (e.g. behind an open menu), `ColorCorrectionEffect` (Brightness, Contrast, Saturation, TintColor; e.g. red tint at low health), `DepthOfFieldEffect`, `SunRaysEffect`, `ColorGradingEffect` (`TonemapperPreset` = Default or **Retro** for a pre-2019 look).
- If an effect doesn't show in Studio, raise **Studio Settings → Rendering → Editor Quality Level**.

## Mood starters (my suggestions, not official values)
- **Cozy interior:** warm OutdoorAmbient, low Atmosphere Density, warm PointLights, light Bloom.
- **Horror:** low Brightness, high Density + Haze with a dark Color, a cold ColorCorrection tint, Contrast up. See Extras - Horror Design.
- Always test on a low graphics setting too.

## Sources (checked 2026-10-23)
- https://create.roblox.com/docs/environment/lighting
- https://create.roblox.com/docs/reference/engine/classes/Lighting (Technology deprecation)
- https://create.roblox.com/docs/reference/engine/enums/Technology
- https://create.roblox.com/docs/environment/atmosphere
- https://create.roblox.com/docs/effects/light-sources
- https://create.roblox.com/docs/environment/post-processing-effects
