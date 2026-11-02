> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau table Library

The `table` library manipulates arrays and tables; Luau adds `find`, `clear`, `clone`, `create`, `freeze` and `isfrozen`.

- **Insert/remove:** `insert(t, v)`, `insert(t, pos, v)`, `remove(t, pos?)` (returns the removed value).
- **Search:** `find` returns the index, or nil. It searches the array part from `init`, which defaults to 1. Checked 2026-10-22 on [table](https://create.roblox.com/docs/reference/engine/libraries/table) and [tables](https://create.roblox.com/docs/luau/tables).
- **Sort:** if both `comp(a, b)` and `comp(b, a)` return true, the error is `invalid order function for sorting`. The page does not say whether the sort is stable.
- **Join:** `concat` joins strings and numbers. `sep` defaults to an empty string. If the start index is past the end, the result is empty.
- **Create:** `create(n, value)` preallocates and fills. Omitting `value` leaves nil holes.
- **Copy:** `clone` returns an unfrozen shallow copy. Nested tables stay shared. The library page does not mention the metatable.
- **Clear:** `clear` sets every key to nil, makes `#` return 0, and keeps the array capacity.
- **Freeze:** `freeze` is shallow and returns the same table. A write throws. A nested table can still be changed. The tables guide says freezing is permanent and that freezing a table that is already frozen errors.
- **Move:** `move(src, a, b, t, dst?)` copies ranges.
- **Pack/unpack:** `pack(...)` with `.n`; `unpack(t, i, j)`.

```lua
local leaderboard = { {name="A", score=5}, {name="B", score=9} }
table.sort(leaderboard, function(a, b) return a.score > b.score end)
local CONFIG = table.freeze({ MaxPets = 50 })
```

## Links
[[Luau Language]] - [[Luau Tables]] - [[Luau Arrays]] - [[Luau Varargs]] - [[Luau Performance Tips]] - [[Luau Length Operator and Holes]] - [[Roblox Wiki]]
