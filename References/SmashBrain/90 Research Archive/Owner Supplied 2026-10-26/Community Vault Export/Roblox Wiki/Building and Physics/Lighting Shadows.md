> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Lighting Shadows

> [!success] Checked 2026-10-22
> Source: [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting). The `ColorShift_Bottom` sentence calls `GlobalShadows` enabled the default. `ShadowSoftness` defaults to `0.2`. The page publishes no softness range and no shadow map size.

`GlobalShadows` and `ShadowSoftness` are both `ReadWrite`, security `None`, and they load and save. Environment scales are on [[Lighting Environment Scale]]. The style and technology split stays on [[Lighting Technologies]].

- `GlobalShadows` is a boolean. The property section does not use the word default. The `ColorShift_Bottom` sentence on the same page says enabled is the default.
- `true` renders shadows in sheltered areas from the sun and moon. `Ambient` colors those sheltered areas. `OutdoorAmbient` colors the rest.
- `false` draws no shadows and makes no indoor and outdoor split. `Ambient` colors everywhere, and `OutdoorAmbient` does nothing.
- Shadows use voxels of `4×4×4` studs. An object needs to be larger than that to show a realistic shadow. Shadows are recalculated when `BasePart`s move.
- `LightingChanged` does not fire for `GlobalShadows`. `Changed` or `GetPropertyChangedSignal` still report that write.
- `ShadowSoftness` is a float. It controls how blurry the shadows are and defaults to `0.2`. The page publishes no range.
- `ShadowSoftness` only works when `Technology` is `ShadowMap` or `Future` and the device can render shadow maps.

## Links
[[Lighting Ambient]] · [[Lighting Environment Scale]] · [[Lighting Technologies]] · [[Lighting Fog]] · [[Lighting Exposure]] · [[Lighting Clock]] · [[Global Lighting]] · [[Lighting Service]] · [[Building and Physics]] · [[Roblox Wiki]]
