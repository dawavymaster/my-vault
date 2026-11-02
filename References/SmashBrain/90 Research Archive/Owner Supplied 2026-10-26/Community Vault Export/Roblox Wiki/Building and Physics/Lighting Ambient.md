> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Lighting Ambient

> [!success] Checked 2026-10-22
> Source: [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting). `Brightness` is a float. The page publishes no default and no range. `Ambient` defaults to `[0, 0, 0]`. `OutdoorAmbient` defaults to `[127, 127, 127]`.

`Brightness` is how strongly the sun or moon lights the place. `Ambient` is the indoor hue, and `OutdoorAmbient` is the outdoor hue. All three are `ReadWrite`, security `None`, and they load and save. Fog distances are on [[Lighting Fog]].

- `Brightness` is a `float`. The page calls it the intensity of illumination in the place, then says changing it influences the sun or moon. It publishes no default and no numeric range.
- `Ambient` and `OutdoorAmbient` also change how bright the place looks. The page's example is `OutdoorAmbient` at `[255, 255, 255]`, which looks brighter than its default of `[127, 127, 127]`.
- `Ambient` is a `Color3`. It is the hue in areas occluded from the sky, such as indoors. It defaults to `[0, 0, 0]`. While each of its channels stays at or below the matching `OutdoorAmbient` channel, that hue stays in the occluded areas.
- `OutdoorAmbient` is a `Color3`. It defaults to `[127, 127, 127]`. While each `Ambient` channel stays at or below the matching channel, the outdoor hue comes from this property. The effective value is clamped so each channel is at least the matching `Ambient` channel. If an `Ambient` channel is higher, that `Ambient` hue starts to show outdoors.
- With `GlobalShadows` disabled, indoor and outdoor are not distinguished. `OutdoorAmbient` is ignored and `Ambient` is applied everywhere.

## Links
[[Lighting Fog]] · [[Lighting Exposure]] · [[Lighting Clock]] · [[Lighting Environment Scale]] · [[Global Lighting]] · [[Lighting Technologies]] · [[Atmosphere Object]] · [[Lighting Service]] · [[Building and Physics]] · [[Roblox Wiki]]
