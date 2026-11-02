> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau math Library

The `math` library provides numeric helpers; Luau adds game-friendly extras like `clamp`, `sign`, `round`, `noise`, `map` and `lerp`.

- **Rounding:** `floor`, `ceil`, `round`. A midpoint rounds away from zero, so `0.5` becomes `1` and `-0.5` becomes `-1`. Checked 2026-10-22 on [math](https://create.roblox.com/docs/reference/engine/libraries/math).
- **Clamp:** `math.clamp(x, min, max)` returns `x` inside `[min, max]`. `max` must be greater than or equal to `min`. The page does not say what happens when that is reversed.
- **Sign and NaN:** `sign` is `-1`, `0`, or `1`. Comparing a value to `math.nan` is always false. Use `math.isnan`. `math.isfinite` is false for NaN and for both infinities.
- **Interpolation:** `math.lerp(a, b, t)` is `a + (b - a) * t`. `t` outside 0 to 1 is allowed. `math.map` remaps a range and the page does not say it clamps.
- **Log:** `math.log` with no base is the natural log. The documented default base is `e`.
- **Noise:** see [[math.noise]]. Integer coordinates return 0, and the result can fall outside `-1` to `1`.
- **Constants:** `math.huge` (infinity), `math.pi`.
- **Random:** `math.random()` with no arguments is from 0 inclusive to 1 exclusive. One integer argument is 1 through that integer. Two integers are inclusive. `randomseed` makes one shared sequence. Independent streams are [[Random]].
- For weighted gacha rolls, sum weights and pick with one random number.

```lua
local rng = Random.new()
local function roll(weights: { [string]: number }): string
    local total = 0
    for _, w in weights do total += w end
    local r = rng:NextNumber() * total
    for name, w in weights do
        r -= w
        if r <= 0 then return name end
    end
    return next(weights)
end
```

## Links
[[Luau Language]] - [[math.noise]] - Color3 - [[Luau Numbers and Integer Precision]] - [[Luau vector Type]] - [[Luau bit32 Library]] - [[Random]] - [[Eggs and Gacha]] - [[Luau Performance Tips]] - [[Roblox Wiki]]
