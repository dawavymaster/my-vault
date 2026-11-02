> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau String Patterns

Luau uses Lua patterns (not full regular expressions) in `string.find`, `match`, `gmatch` and `gsub`.

- **Classes:** `%a` letters, `%d` digits, `%s` whitespace, `%w` alphanumeric, `%p` punctuation, `%l` lower, `%u` upper, `%x` hex, `%c` control. Uppercase negates (`%D` = non-digit). `.` = any byte.
- **Sets:** `[%w_]`, `[^,]` (not comma).
- **Quantifiers:** `*` (0+, greedy), `+` (1+), `-` (0+, lazy), `?` (0 or 1). They apply to a single class only, not groups.
- **Anchors:** `^` start, `$` end.
- **Captures:** `(...)`; `()` captures a position; `%1` back-reference.
- **Special:** `%b()` balanced pair, `%f[%w]` frontier (word boundary).
- **Escape** magic chars `( ) . % + - * ? [ ^ $` with `%`.
- **No alternation `|`**, no `{n}` counts.
- `gsub` replacement can be a string (`%1`), table or function.
- Patterns work on bytes; use `utf8.charpattern` for characters.

```lua
local key, value = ("speed = 16"):match("^(%w+)%s*=%s*(%d+)$")
local clean = ("Hi!!  there"):gsub("%p", "")
for num in ("a1 b22 c333"):gmatch("%d+") do print(num) end
```

## Links
[[Luau Language]] - [[Luau string Library]] - [[Luau Strings]] - [[Luau utf8 Library]] - [[Luau Generalized Iteration]] - [[Text Filtering]] - [[Roblox Wiki]]
