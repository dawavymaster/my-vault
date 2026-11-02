> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Strings

Strings are immutable sequences of bytes, written with `"..."`, `'...'`, `[[long]]` or backticks for [[Luau String Interpolation]].

- **Concatenate** with `..`. Numbers auto-convert: `"x" .. 5`. Repeated `..` in a loop is O(n^2); collect pieces in a table and use `table.concat`.
- **Length:** `#s` counts bytes, not characters. Emoji and accented letters are several bytes; use the [[Luau utf8 Library]].
- **Indexing is 1-based** and negative indexes count from the end: `s:sub(-3)` is the last 3 bytes.
- **Methods:** strings share the `string` table as metatable, so `s:upper()` = `string.upper(s)`. See [[Luau string Library]].
- **Escapes:** `\n`, `\t`, `\"`, `\\`, `\u{1F600}`, `\z` (skip whitespace).
- Strings are interned; comparing with `==` is cheap.
- Text shown to other players must go through [[Text Filtering]].

```lua
local parts = {}
for i = 1, 3 do table.insert(parts, tostring(i)) end
print(table.concat(parts, ", ")) --> 1, 2, 3
```

## Links
[[Luau Language]] - [[Luau string Library]] - [[Luau String Patterns]] - [[Luau String Interpolation]] - [[Luau utf8 Library]] - [[Luau table Library]] - [[Text Filtering]] - [[Roblox Wiki]]
