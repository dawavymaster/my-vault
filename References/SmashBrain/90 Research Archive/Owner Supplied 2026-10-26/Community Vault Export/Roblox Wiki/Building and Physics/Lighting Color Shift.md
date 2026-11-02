> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Lighting Color Shift

> [!success] Checked 2026-10-22
> Source: [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting). `ColorShift_Top` tints surfaces facing the sun or moon. `ColorShift_Bottom` tints the opposite surfaces. The page publishes no default for either hue.

Both properties are `Color3`, `ReadWrite`, security `None`, and they load and save. The indoor and outdoor hues stay on [[Lighting Ambient]].

- `ColorShift_Top` is the hue in light reflected from surfaces facing the sun or moon. Where the sun is directly overhead a `BasePart`, that shift applies only to the top surface.
- `ColorShift_Bottom` is the hue in light reflected from the opposite surfaces. Where the sun is directly overhead, that shift applies only to the bottom surface.
- Which surfaces each hue reaches depends on the part's position and orientation relative to the sun or moon. The overhead sun is the only case the page spells out.
- Changing `Brightness` increases or reduces either effect. The page does not say by how much.
- Both hues interact with `Ambient` and `OutdoorAmbient` when those are greater than `[0, 0, 0]`. The page does not say how they combine.
- The `ColorShift_Bottom` text says its influence is very hard to identify when `GlobalShadows` is enabled, and that sentence calls enabled the default. The `ColorShift_Top` text does not say that. Shadows stay on [[Lighting Shadows]].

No two sentences disagree about which hue tints which face.

## Links
[[Lighting Ambient]] · [[Lighting Shadows]] · [[Building and Physics]] · [[Roblox Wiki]]
