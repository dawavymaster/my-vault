> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Dictionaries

A dictionary is a table keyed by non-sequential values, usually strings, used for records, lookups and sets.

- **Create:** `{ Coins = 0, Level = 1 }` or `{ ["Key With Space"] = true }`.
- **Access:** `d.Coins` or `d["Coins"]`; dot syntax only works for identifier-like string keys.
- **Delete:** `d.Coins = nil`.
- **Count:** `#d` is **0** (or meaningless) for dictionaries. Count with a loop.
- **Order:** iteration order is undefined and can change between runs.
- **Sets:** `seen[player] = true`; Instances and tables work as keys.
- **Lookups beat searches:** `ownedPets[petId]` is O(1); `table.find` on an array is O(n).
- **Remotes and DataStores** want string keys. Numeric keys are often turned into strings, and mixed tables can lose data. Convert IDs with `tostring`.
- Weak-keyed caches: set `__mode = "k"` in a metatable so dead Instances can be collected.

```lua
local function count(d): number
    local n = 0
    for _ in d do n += 1 end
    return n
end
```

## Links
[[Luau Language]] - [[Luau Tables]] - [[Luau Arrays]] - [[Luau Generalized Iteration]] - [[Metatables]] - DataStoreService - [[Roblox Wiki]]
