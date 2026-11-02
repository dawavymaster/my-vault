> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# math.noise

> [!warning] The same page gives two ranges
> Checked 2026-10-22. [math.noise](https://create.roblox.com/docs/reference/engine/libraries/math). It says the value is most often between `-1` and `1`, and sometimes outside that. It also says fractional coordinates gradually fluctuate between `-0.5` and `0.5`. If the interval matters, clamp the result.

`math.noise(x, y, z)` is Perlin noise. A missing `y` or `z` is `0`. If `x`, `y`, and `z` are all integers, the result is `0`. The same coordinates always return the same value.

The noise repeats every 256 on each axis. `math.noise(x, y, z)` and `math.noise(x + 256, y, z)` are identical.

## Links
[[Luau math Library]] · [[Luau Language]]
