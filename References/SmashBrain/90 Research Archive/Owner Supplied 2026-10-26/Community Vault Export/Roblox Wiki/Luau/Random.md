> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Random

> [!success] Checked 2026-10-22
> [Random](https://create.roblox.com/docs/reference/engine/datatypes/Random).

`Random.new()` with no seed uses an internal entropy source. A seed is truncated toward zero. It should be inside -9007199254740991 to 9007199254740991. A seed outside that range is clamped to 0. The page says seeds of 0, 0.99, and `math.random()` produce the same generator, because `math.random()` with no arguments is in [0, 1) and truncates to 0. Store a seed with `math.random(max)` if you need the same sequence later.

`NextInteger` is inclusive on both ends. If `min` is greater than `max`, they are swapped. Both arguments are truncated toward zero. `NextNumber()` is inclusive on 0 and 1. `NextNumber(min, max)` is inclusive on both ends. `NextUnitVector` is uniform on the unit sphere.

`Shuffle` changes the array part in place and ignores the hash part. A nil hole throws, because the length could change. It does not call metamethods. It is a Fisher-Yates shuffle, so the number of `NextInteger` calls stays the same for a given length. `Clone` copies the state. After that, the two generators advance separately.

## Links
[[Luau math Library]] · [[Luau Language]]
