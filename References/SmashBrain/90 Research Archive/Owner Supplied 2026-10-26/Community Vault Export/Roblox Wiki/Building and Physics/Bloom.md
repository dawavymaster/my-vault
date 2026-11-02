> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Bloom

> [!success] Checked 2026-10-22
> Source: [BloomEffect](https://create.roblox.com/docs/reference/engine/classes/BloomEffect). The page publishes no default for `Intensity`, `Size`, or `Threshold`, and no blur radius.

`BloomEffect` makes brighter colors glow. The page compares that glow to a neon material on everything, including the `Sky`. Several bloom effects can be on at once, and they compose together. It works only while `Enabled` and while parented to `Lighting` or `CurrentCamera`. It may render differently depending on the Studio Quality Level.

- `Intensity` is how strongly colors that pass `Threshold` additively blend with themselves. A higher value makes those colors brighter. The page publishes no default and no range. It is a float, `ReadWrite`, security `None`, and it loads and saves.
- `Size` is the radius of the bloom in pixels. The page says that radius works in a similar manner to `BlurEffect.Size` and does not state a pixel count. A larger value makes a wider bloom. A value of `0` disables the bleed and leaves the color adjustment on. The page publishes no default and no other numeric range. It is a float, `ReadWrite`, security `None`, and it loads and saves.
- `Threshold` is how bright a color can be before it blooms. `1` blooms only pure white. `0` blooms every color. The page publishes no default and does not say other values are clamped. It is a float, `ReadWrite`, security `None`, and it loads and saves.

No two sentences on these properties disagree. Color shift stays on [[Lighting Color Shift]]. Sun rays stay on [[Sun Rays]].

## Links

[[Lighting Color Shift]] · [[Sun Rays]] · [[Current Camera]] · [[Post-Processing Effects]] · [[ColorCorrection and Blur Effects]] · [[Bloom and SunRays Effects]] · [[Building and Physics]]
