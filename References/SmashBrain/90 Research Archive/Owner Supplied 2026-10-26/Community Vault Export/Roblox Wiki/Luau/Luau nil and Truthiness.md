> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau nil and Truthiness

In Luau only `nil` and `false` are falsy; everything else, including `0` and `""`, is truthy.

- `if 0 then` runs. `if "" then` runs. Do not port JavaScript/Python habits.
- **Default values:** `local speed = opts.speed or 16`. Gotcha: this breaks when `false` is a valid value; use an explicit `if opts.speed == nil`.
- **Ternary-ish:** `cond and a or b` fails when `a` is falsy. Prefer [[Luau If-Expressions]]: `if cond then a else b`.
- `and`/`or` return one of their operands, not a boolean.
- Reading a missing table key gives `nil`, not an error. Indexing `nil` (`nil.x`) is an error: "attempt to index nil".
- Setting a table field to `nil` deletes it (see [[Luau nil in Tables]]).
- Functions that find things (`FindFirstChild`) return `nil` on failure; check before use. In strict mode the type is `Instance?` and must be refined (see [[Luau Type Refinement]]).

```lua
local part = workspace:FindFirstChild("Door")
if part then part.Transparency = 1 end
```

## Links
[[Luau Language]] - [[Luau Data Types]] - [[Luau If-Expressions]] - [[Luau nil in Tables]] - [[Luau Type Refinement]] - [[FindFirstChild and WaitForChild]] - [[Roblox Wiki]]
