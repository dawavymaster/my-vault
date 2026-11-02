> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau bit32 Library

`bit32` does bitwise operations on numbers treated as unsigned 32-bit integers; Luau has no `&`, `|`, `~` or `<<` operators.

- **Logic:** `band`, `bor`, `bxor`, `bnot`, `btest` (true if `band` is non-zero).
- **Shifts:** `lshift`, `rshift` (logical), `arshift` (arithmetic), `lrotate`, `rrotate`.
- **Fields:** `extract(n, field, width)` and `replace(n, v, field, width)` read/write bit ranges.
- **Counting:** `countlz`, `countrz` (leading/trailing zeros), `byteswap`.
- Numbers are converted to unsigned 32-bit integers before use. A fractional input is rounded to the nearest whole number. Checked 2026-10-22 on [bit32](https://create.roblox.com/docs/reference/engine/libraries/bit32). `extract` numbers bits from 0. `field` must be 0 to 31, and `width` must be 1 to `32 - field`. A value outside that range errors. A shift whose absolute size is above 31 becomes 0. An arithmetic shift of that size becomes 0 or `0xFFFFFFFF`.
- **Uses:** packing flags (owned upgrades, settings toggles) into one number for compact saves or remotes, hashing, collision masks.
- For bigger binary data, use the [[Luau buffer Library]].
- Doubles can hold 53-bit integers, but bit32 only sees 32 bits.

```lua
local FLAGS = { DoubleCoins = 0, VIP = 1, AutoHatch = 2 }
local mask = 0
mask = bit32.bor(mask, bit32.lshift(1, FLAGS.VIP))
local hasVip = bit32.btest(mask, bit32.lshift(1, FLAGS.VIP))
```

## Links
[[Luau Language]] - [[Luau Numbers and Integer Precision]] - [[Luau buffer Library]] - [[Luau math Library]] - DataStoreService - [[Roblox Wiki]]
