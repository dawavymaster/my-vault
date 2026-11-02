> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau __index and __newindex

> [!warning] `__newindex` as a table is only half specified
> Checked 2026-10-22. [Metatables](https://create.roblox.com/docs/luau/metatables). The page says a `__newindex` table means that table will be indexed. It does not say the assigned value is written there.

`__index` runs when `table[key]` is read and the current value is `nil`. `__newindex` runs when `table[key] = value` and the current value is `nil`. A key that already holds a non-nil value is read and written directly. In a table, a missing key and a `nil` value are the same. See [[Luau nil in Tables]].

- **`__index` as a table:** Luau looks the key up there (and follows its metatable chain). This is how methods are shared in [[Luau OOP Classes]].
- **`__index` as a function:** `function(t, key)` returns a computed value, e.g. lazy loading or error on typos.
- **`__newindex` as a function:** `function(t, key, value)`. A normal assignment inside `__index` does not store when `__newindex` is set, so the next read calls `__index` again. Use [[Luau rawget and rawset|rawset]].
- **`__newindex` as a table:** the page says that table will be indexed. It does not say the new value is stored in it.
- **Read-only proxy:** empty table + `__index = real` + `__newindex = error`. (`table.freeze` is simpler for plain data.)
- **Strict config:** `__index` that errors on unknown keys catches misspelled names early.
- Each `__index` hop costs a lookup; deep inheritance chains are slower.

```lua
local Strict = setmetatable({ Speed = 16 }, {
    __index = function(_, k) error(`Unknown key {k}`, 2) end,
    __newindex = function() error("read-only", 2) end,
})
print(Strict.Speed) -- 16; Strict.Sped errors
```

## Links
[[Luau Language]] - [[Metatables]] - [[Luau Metamethods]] - [[Luau rawget and rawset]] - [[Luau OOP Classes]] - [[Luau Inheritance]] - [[Luau Error Handling]] - [[Roblox Wiki]]
