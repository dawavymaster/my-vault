> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Tables

Tables are Luau's one data structure: associative arrays that act as arrays, dictionaries, objects, sets, modules and namespaces.

- **Create:** `{}`, `{1, 2, 3}`, `{name = "Egg", price = 50}`, `{[key] = value}`.
- **Two internal parts:** an array part (keys 1..n) and a hash part (everything else). See [[Luau Arrays]] and [[Luau Dictionaries]].
- **Reference type:** `local b = a` shares the same table. Copy with `table.clone(a)` (shallow).
- **Any key** except `nil` and NaN: strings, numbers, Instances, tables, functions.
- **Missing keys** read as `nil`; assigning `nil` deletes the key. See [[Luau nil in Tables]].
- **Behaviour** can be customized with [[Metatables]].
- **Freeze** with `table.freeze(t)` for read-only config (shallow).
- Values sent through [[RemoteEvents]] are copied, and mixed or non-string keys can be dropped or converted.
- Library functions: see [[Luau table Library]].

```lua
local pet = { name = "Owl", rarity = "Rare", stats = { speed = 3 } }
print(pet.name, pet["rarity"], pet.stats.speed)
```

## Links
[[Luau Language]] - [[Luau Arrays]] - [[Luau Dictionaries]] - [[Metatables]] - [[Luau table Library]] - [[Luau Length Operator and Holes]] - [[RemoteEvents]] - [[Roblox Wiki]]
