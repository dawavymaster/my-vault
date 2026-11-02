> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Syntax Basics

The core grammar of [[Luau]]: statements, blocks closed with `end`, comments, operators and control flow.

- **Comments:** `-- line` and `--[[ block ]]`. Directives like `--!strict` and `--!native` must be on the first lines.
- **Blocks:** `if ... then ... elseif ... else ... end`, `while cond do ... end`, `repeat ... until cond`, numeric `for i = 1, 10, 2 do` and generic `for k, v in t do`.
- **Operators:** `+ - * / // % ^`, comparison `== ~= < > <= >=`, logic `and or not`, concat `..`, length `#`.
- **Not-equal is `~=`**, not `!=`. There is no `++`, but there is [[Luau Compound Assignment]].
- **Semicolons are optional.** Statements may share a line.
- **Number literals:** `0xFF`, `0b1010`, `1_000_000`.
- `break` exits loops; Luau adds the [[Luau continue Keyword]].
- `repeat ... until` can see locals declared inside its body in the `until` condition.

```lua
for i = 10, 1, -1 do
    if i % 2 == 0 then continue end
    print(i)
end
```

## Links
[[Luau Language]] - [[Luau Variables and Scope]] - [[Luau Functions]] - [[Luau If-Expressions]] - [[Luau Generalized Iteration]] - [[Luau nil and Truthiness]] - [[Roblox Wiki]]
