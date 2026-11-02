> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau If-Expressions

`if cond then a else b` can be used as an expression that returns a value, Luau's safe replacement for the `cond and a or b` idiom.

- **Syntax:** `local x = if hp > 0 then "alive" else "dead"`.
- `elseif` chains work: `if n < 0 then "neg" elseif n == 0 then "zero" else "pos"`.
- The `else` branch is **required**. There is no `end`. Checked 2026-10-22 on [Luau syntax](https://luau.org/syntax).
- Only the chosen branch is evaluated (short-circuit).
- **Why not `and/or`:** `cond and false or true` returns `true` even when `cond` is true, because `false` is falsy. If-expressions do not have that bug. See [[Luau nil and Truthiness]].
- Works inside [[Luau String Interpolation]], function arguments and table constructors.
- The type checker infers a union of both branch types.

```lua
local label = `Rank: {if wins >= 100 then "Pro" elseif wins >= 10 then "Regular" else "New"}`
local shown = if player:GetAttribute("Hidden") then false else true
```

## Links
[[Luau Language]] - [[Luau nil and Truthiness]] - [[Luau Syntax Basics]] - [[Luau Compound Assignment]] - [[Luau String Interpolation]] - [[Luau Type Checking]] - [[Roblox Wiki]]
