> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Lighting Exposure

> [!success] Checked 2026-10-22
> Source: [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting). `ExposureCompensation` is `-5` to `5`. The page publishes no default and no range for `Brightness`.

`ExposureCompensation` biases the scene's exposure before the tonemap step. `Brightness` is the intensity of the sun or moon. `Ambient` and `OutdoorAmbient` are the indoor and outdoor hues, and both save.

- `ExposureCompensation` defaults to `0`, which is no compensation. The range is `-5` to `5`. A value of `1` is twice as much exposure. A value of `-1` is half as much. It saves.
- `Brightness` changes how strongly the sun or moon lights the place. It saves. The page publishes no default and no numeric range. `Ambient` and `OutdoorAmbient` also change how bright the place looks. The page's example is `OutdoorAmbient` at `[255, 255, 255]`, which looks brighter than its default of `[127, 127, 127]`.
- `Ambient` is the hue in areas occluded from the sky, such as indoors. It defaults to `[0, 0, 0]`. While each of its channels stays at or below the matching `OutdoorAmbient` channel, that hue stays in the occluded areas. It saves.
- `OutdoorAmbient` is the outdoor hue. It defaults to `[127, 127, 127]`. The effective value is clamped so each channel is at least the matching `Ambient` channel. If an `Ambient` channel is higher, that `Ambient` hue starts to show outdoors. It saves.
- With `GlobalShadows` disabled, indoor and outdoor are not distinguished. `OutdoorAmbient` is ignored and `Ambient` is applied everywhere.

## Links
[[Global Lighting]] · [[Lighting Technologies]] · [[Lighting Clock]] · [[Atmosphere Object]] · [[Lighting Service]] · [[Building and Physics]] · [[Roblox Wiki]]
