> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Lighting Fog

> [!success] Checked 2026-10-22
> Source: [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting). The page publishes no default and no stud range for `FogStart`, `FogEnd`, or `FogColor`.

Fog is measured from `Workspace.CurrentCamera`. All three properties are `ReadWrite`, security `None`, and they load and save.

- `FogStart` is the depth, in studs, where fog begins to show.
- `FogEnd` is the depth, in studs, where fog is completely opaque.
- `FogColor` is the `Color3` hue of that fog.
- Fog properties are hidden when `Lighting` contains an `Atmosphere`.
- `LightingChanged` does not fire for `FogColor`, `FogStart`, or `FogEnd`. `Changed` or `GetPropertyChangedSignal` still report those writes.

## Links
[[Atmosphere Object]] · [[Lighting Clock]] · [[Lighting Exposure]] · [[Global Lighting]] · [[Lighting Technologies]] · [[Lighting Service]] · [[Building and Physics]] · [[Roblox Wiki]]
