> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau rawget and rawset

> [!success] Checked against the Luau standard library
> Checked 2026-10-22. [Luau standard library](https://luau.org/library). The stack-overflow case is on [metatables](https://create.roblox.com/docs/luau/metatables).

These calls read and write a table without using its metatable.

- `rawget(t, k)` returns the value stored at `k`, or `nil` when that key is not in the table. It bypasses `__index`.
- `rawset(t, k, v)` stores `v` at `k`. It bypasses `__newindex`. The library entry does not show a return value.
- Inside `__index`, a normal `t[k] = v` does not store the value when `__newindex` is also set. The next read calls `__index` again. The metatables page shows that loop as a stack overflow. `rawset` is the call that stores the value. See [[Luau __index and __newindex]].
- `rawlen` returns the length and bypasses `__len`. On a string it is the same as `#s` or `string.len`.
- `rawequal(a, b)` is true when both values have the same type and are the same object, or when they are equal value types. The entry does not mention `__eq`.

`setmetatable` works on tables only. If the metatable already has `__metatable`, `setmetatable` errors. `getmetatable` then returns that `__metatable` value, which may not be a table.

## Links
[[Luau Language]] - [[Metatables]] - [[Luau Metamethods]] - [[Luau __index and __newindex]] - [[Luau Tables]] - [[Roblox Wiki]]
