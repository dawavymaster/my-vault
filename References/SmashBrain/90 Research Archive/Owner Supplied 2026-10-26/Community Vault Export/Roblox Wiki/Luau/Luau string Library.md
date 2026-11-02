> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau string Library

The `string` library holds text functions; every string can call them as methods (`s:lower()`).

- **Bytes, not characters:** `#s` and `string.len` count bytes. Comparisons are ASCII byte order, so `"100" < "20"` is true. Use [[Luau utf8 Library]] for codepoints. `utf8.len` returns nil on invalid UTF-8. Checked 2026-10-22 on [strings](https://create.roblox.com/docs/luau/strings).
- **Case/shape:** `upper`, `lower`, `rep(s, n, sep?)`, `reverse`, `len`.
- **Slicing:** `sub(s, i, j)` with negative indexes from the end.
- **Bytes:** `byte(s, i)`, `char(65)`.
- **Search:** `find(s, pat, init, plain)` - pass `plain = true` to search literal text. `match`, `gmatch`, `gsub` use [[Luau String Patterns]].
- **Split (Roblox/Luau extra):** `s:split(",")` returns an array of pieces (the separator is plain text, not a pattern; it defaults to `","`).
- **Format:** `string.format("%d coins, %.1f%%", n, pct)`; `%q` quotes safely; `%s` calls `tostring`.
- **Binary:** `string.pack` / `string.unpack` serialize numbers to bytes; [[Luau buffer Library]] is usually better.
- Trimming: `s:match("^%s*(.-)%s*$")`.
- No built-in `startsWith`: use `s:sub(1, #p) == p`.

```lua
local csv = "Egg,Owl,Hawk"
for i, name in csv:split(",") do
    print(i, name:upper(), string.format("%03d", i))
end
```

## Links
[[Luau Language]] - [[Luau Strings]] - [[Luau String Patterns]] - [[Luau String Interpolation]] - [[Luau utf8 Library]] - [[Luau buffer Library]] - [[Roblox Wiki]]
