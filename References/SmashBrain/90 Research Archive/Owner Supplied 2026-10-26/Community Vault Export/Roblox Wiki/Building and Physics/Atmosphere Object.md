> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Atmosphere Object

An Atmosphere instance in Lighting simulates air: distance haze, fog colour and sun glare. It replaced most uses of the old `FogStart`/`FogEnd`.

- **Density:** more particles hide objects and terrain. It does not change the skybox directly. The class page does not publish a numeric range. Checked 2026-10-22 on [Atmosphere](https://create.roblox.com/docs/reference/engine/classes/Atmosphere).
- **Offset:** higher silhouettes the horizon. Lower blends distant objects into the sky. Too low and the skybox shows through objects.
- **Color / Decay:** `Color` is the hue. `Decay` is the hue away from the sun. Decay is visible only when both `Haze` and `Glare` are above 0.
- **Glare:** the glow around the sun. It is visible only when `Haze` is above 0.
- **Fog:** while an Atmosphere is in Lighting, the fog properties are hidden.
- **Tip:** tween its properties with TweenService for day/night or weather shifts.

## Links
[[Building and Physics]] · [[Lighting Technologies]] · [[Sky Object and Skyboxes]] · [[Dynamic Clouds]] · [[Post-Processing Effects]] · Lighting · TweenService · [[Roblox Wiki]]
