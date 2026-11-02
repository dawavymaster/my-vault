> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Length Operator and Holes

`#t` returns a "border" of the array part: an index n where `t[n] ~= nil` and `t[n+1] == nil`. With holes, any border may be returned.

- `#{1, 2, 3}` is `3`, reliable.
- `#{1, nil, 3}` might be `3` or `1`. Undefined - never depend on it.
- `#` ignores string keys: `#{a = 1}` is `0`.
- Setting `t[2] = nil` in the middle of an array **creates a hole**; use `table.remove` to shift instead.
- `ipairs` stops at the first hole; generalized iteration visits all keys.
- `#` on a string counts bytes. With an `__len` metamethod, `#` calls it.
- **Fix:** keep arrays dense, or track a separate `count` field, or use a dictionary when gaps are meaningful.
- Holes also break `table.insert`, `table.concat` and remote/DataStore serialization of arrays.

```lua
local t = {1, 2, 3, 4}
t[2] = nil         -- hole, #t now unreliable
table.remove(t, 2) -- correct way: {1, 3, 4} from the original
```

## Links
[[Luau Language]] - [[Luau Arrays]] - [[Luau nil in Tables]] - [[Luau Tables]] - [[Luau Common Gotchas]] - [[Luau table Library]] - [[Roblox Wiki]]
