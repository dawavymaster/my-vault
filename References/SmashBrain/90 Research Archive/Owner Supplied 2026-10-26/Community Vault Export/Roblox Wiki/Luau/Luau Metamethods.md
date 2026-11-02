> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Metamethods

> [!success] Comparison and weak mode match the metatables page
> Checked 2026-10-22. [Metatables](https://create.roblox.com/docs/luau/metatables).

Metamethods are the special keys in a [[Metatables|metatable]] that Luau calls when an operation on a table has no normal meaning.

- **Lookup:** `__index` (missing key read), `__newindex` (new key write). See [[Luau __index and __newindex]].
- **Call:** `__call` lets a table be called like a function: `t(...)`.
- **Text:** `__tostring` used by `print`/`tostring`; `__concat` for `..`.
- **Arithmetic:** `__add __sub __mul __div __idiv __mod __pow __unm`.
- **Comparison:** `__eq`, `__lt`, `__le`. Both values need that same metamethod function and the same basic type. It does not run for a table compared with a table that lacks that function, or for a userdata compared with a table. Relational operators need `__lt`. `__le` is optional and is the case where `<=` must not be the inverse of `<`.
- **Length:** `__len` for `#`. Bypass it with [[Luau rawget and rawset|rawlen]].
- **Iteration:** `__iter` for [[Luau Generalized Iteration]]; returns an iterator triple.
- **Weak tables:** `__mode` is `"k"`, `"v"`, `"kv"`, or `"vk"`. See [[Luau Weak Tables and Caches]].
- **Protection:** `__metatable` hides and locks the metatable.
- Not supported: `__gc`, `__close`, `__pairs`/`__ipairs` (use `__iter`).

```lua
local Vec = {}
Vec.__index = Vec
Vec.__add = function(a, b) return setmetatable({ x = a.x + b.x }, Vec) end
Vec.__tostring = function(v) return `Vec({v.x})` end
print(setmetatable({x = 1}, Vec) + setmetatable({x = 2}, Vec)) --> Vec(3)
```

## Links
[[Luau Language]] - [[Metatables]] - [[Luau __index and __newindex]] - [[Luau OOP Classes]] - [[Luau Generalized Iteration]] - [[Luau Compound Assignment]] - [[Roblox Wiki]]
