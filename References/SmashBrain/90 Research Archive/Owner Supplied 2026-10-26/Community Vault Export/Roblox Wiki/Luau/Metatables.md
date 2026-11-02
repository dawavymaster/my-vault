> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Metatables

> [!warning] The string-library sentence is not on the page checked today
> Checked 2026-10-22. [Metatables](https://create.roblox.com/docs/luau/metatables) and the [Luau standard library](https://luau.org/library). `setmetatable` is tables only. The library page does not say that strings share the `string` library, or that Roblox userdata metatables are locked.

A metatable is a table attached to another table that overrides its behaviour through special keys called metamethods.

- **Attach:** `setmetatable(t, mt)` returns `t`. **Read:** `getmetatable(t)`.
- **Main uses:** classes ([[Luau OOP Classes]]), default values, read-only proxies, operator overloading, weak caches, custom iteration.
- **Key metamethods:** `__index`, `__newindex`, `__call`, `__tostring`, arithmetic and comparison, `__len`, `__iter`, `__mode`. Full list: [[Luau Metamethods]].
- **Bypass:** [[Luau rawget and rawset]]. `rawget` skips `__index`. `rawset` skips `__newindex`. `rawlen` skips `__len`. `rawequal` is same-object or value equality, and that entry does not mention `__eq`.
- **Lock:** setting `__metatable` makes `getmetatable` return that value, which may not be a table, and `setmetatable` errors.
- `setmetatable` works on tables only. For a value that is not a table or userdata, `getmetatable` returns the metatable shared by that type. An older sentence says strings share the `string` library and Roblox userdata metatables are locked. The library page checked 2026-10-22 does not say that.
- `__gc` is not supported in Luau.
- In strict mode, type the result with `typeof(setmetatable(...))`.

```lua
local defaults = { speed = 16 }
local settings = setmetatable({}, { __index = defaults })
print(settings.speed) --> 16 (falls back)
```

## Links
[[Luau Language]] - [[Luau Metamethods]] - [[Luau __index and __newindex]] - [[Luau rawget and rawset]] - [[Luau Weak Tables and Caches]] - [[Luau OOP Classes]] - [[Luau Tables]] - [[Luau Inheritance]] - [[Roblox Wiki]]
