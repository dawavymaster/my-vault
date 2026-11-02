> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Variables and Scope

Variables are global unless declared with `local`; locals are lexically scoped to the block they are declared in, and are faster and safer.

- **Always use `local`.** Globals live in the script environment, are slower to access, and leak between functions. Linting flags them.
- **Scope:** a local exists from its declaration to the `end` of its enclosing block (function, loop, `if`, `do ... end`).
- **Shadowing:** an inner `local x` hides an outer `x`; the linter warns because it causes bugs.
- **Multiple assignment:** `local a, b = 1, 2`; swap with `a, b = b, a`. Extra names get `nil`.
- **Limit:** a function can have at most 200 locals; split huge functions or group values in a table.
- **Forward declare** a local function you need before its body: `local helper` then `function helper() end` later (or `helper = function() end`).
- Locals captured by inner functions become upvalues (see [[Luau Closures and Upvalues]]).
- `_G` and `shared` are global tables shared across scripts in the same VM; prefer [[ModuleScripts]].

```lua
local count = 0
do
    local count = 5 -- shadows, outer stays 0
end
```

## Links
[[Luau Language]] - [[Luau Syntax Basics]] - [[Luau Closures and Upvalues]] - [[Luau Functions]] - [[ModuleScripts]] - [[Luau Performance Tips]] - [[Roblox Wiki]]
