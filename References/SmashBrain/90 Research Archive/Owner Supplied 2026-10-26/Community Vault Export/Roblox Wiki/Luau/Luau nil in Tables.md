> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau nil in Tables

A table cannot store `nil` as a value: assigning `nil` removes the key, and `nil` can never be a key.

- `t.x = nil` deletes `x`. There is no difference between "missing" and "set to nil".
- `t[nil] = 1` errors: "table index is nil". Common cause: a variable you thought held a key is `nil`.
- Array constructors with `nil` (`{a, nil, c}`) create holes; see [[Luau Length Operator and Holes]].
- To mean "explicitly empty", use a sentinel like `false` or a unique table `local NONE = table.freeze({})`.
- `table.pack(...)` keeps the true count in `.n`, so nil arguments survive.
- [[RemoteEvents]] drop nil entries; arguments that are `nil` arrive as `nil`, but an array with gaps may be cut off.
- In types, `{ name: string? }` means the field may be missing.

```lua
local NONE = table.freeze({})
local cache = {}
cache.lastTarget = NONE   -- "known to be nothing"
if cache.lastTarget == NONE then print("cleared") end
```

## Links
[[Luau Language]] - [[Luau nil and Truthiness]] - [[Luau Tables]] - [[Luau Length Operator and Holes]] - [[Luau Varargs]] - [[Luau Common Gotchas]] - [[RemoteEvents]] - [[Roblox Wiki]]
