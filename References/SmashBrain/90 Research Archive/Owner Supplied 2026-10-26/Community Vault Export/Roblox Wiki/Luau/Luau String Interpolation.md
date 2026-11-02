> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau String Interpolation

Backtick strings insert expressions. `` `Hello {world}!` `` prints the value of `world`.

> [!success] Checked 2026-10-22
> [Strings](https://create.roblox.com/docs/luau/strings). Any expression can sit in the braces, including math and a call. A backslash escapes a backtick, a brace, or a backslash. The example is `` `Hello \`\{world\}\`!` ``.

The strings page does not state a `tostring` rule, a ban on using the string as a call or a type, format specifiers, a line-continuation rule, or a speed comparison with `..`. Those limits are not stated here.

User text that other players see still goes through [[Text Filtering]].

```lua
local world = "world"
local number = 1
print(`Hello {world}, {number + 1} times!`)
```

## Links
[[Luau Language]] - [[Luau Strings]] - [[Luau string Library]] - [[Luau If-Expressions]] - [[Text Filtering]] - [[Roblox Wiki]]
