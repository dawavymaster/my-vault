> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Numbers and Integer Precision

Every Luau `number` is a 64-bit IEEE double; there is no separate integer type at runtime.

- **Integers are exact up to 2^53** (about 9 quadrillion). Above that, odd numbers get rounded. Big simulator currencies can lose precision; store as strings, two numbers, or a mantissa/exponent pair.
- `7 / 2` is `3.5`. Use floor division `7 // 2` = `3`, or `math.floor`.
- `1 == 1.0` is true; `tostring(3.0)` prints `3`.
- **Float error:** `0.1 + 0.2 ~= 0.3`. Compare with a tolerance: `math.abs(a - b) < 1e-6`.
- `math.huge` is infinity; `0/0` is NaN, and `NaN ~= NaN` (test with `x ~= x`).
- `%` is floored modulo: `-1 % 3 == 2`.
- `tonumber("12")` returns `12`; `tonumber("abc")` returns `nil`. `tonumber("ff", 16)` = 255.
- `string.format("%.2f", x)` for display; `%d` needs an integral value.
- Literals: `0xFF`, `0b101`, `1e6`, `1_000`.

```lua
local big = 2^53
print(big + 1 == big) --> true
```

## Links
[[Luau Language]] - [[Luau Data Types]] - [[Luau math Library]] - [[Luau Common Gotchas]] - [[Luau bit32 Library]] - DataStoreService - [[Roblox Wiki]]
