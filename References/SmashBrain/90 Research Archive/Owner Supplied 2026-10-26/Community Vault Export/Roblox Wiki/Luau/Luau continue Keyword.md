> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau continue Keyword

`continue` skips the rest of the current loop iteration and jumps to the next one; it is a Luau addition not found in standard Lua 5.1.

- Works in `for`, `while`, and `repeat` loops. Like `break`, it must be the last statement in its block. Checked 2026-10-22 on [Luau syntax](https://luau.org/syntax).
- It is not a keyword. `continue` as a statement skips the rest of the iteration. `continue()` is a function call. Old code that uses the name as a variable still works.
- Use it for guard clauses that keep loop bodies flat instead of deeply nested `if` blocks.
- **Gotcha in `repeat ... until`:** `continue` cannot skip past a local that the `until` condition uses; the compiler rejects that case.
- There is no `goto` in Luau, so `continue` and `break` are the only loop-control statements.
- Pairs well with [[Luau Generalized Iteration]] and CollectionService tag loops.

```lua
for _, player in game:GetService("Players"):GetPlayers() do
    local char = player.Character
    if not char then continue end
    char:PivotTo(CFrame.new(0, 10, 0))
end
```

## Links
[[Luau Language]] - [[Luau Syntax Basics]] - [[Luau Generalized Iteration]] - [[Luau Compound Assignment]] - [[Luau If-Expressions]] - CollectionService - [[Roblox Wiki]]
