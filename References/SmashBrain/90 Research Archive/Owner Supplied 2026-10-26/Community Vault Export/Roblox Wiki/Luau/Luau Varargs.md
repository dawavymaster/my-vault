> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Varargs

`...` lets a function accept any number of arguments and forward them unchanged.

- Declare: `local function log(prefix, ...)`. Inside, `...` is a list of values, not a table.
- **Count** with `select("#", ...)`, which counts trailing `nil`s; `#{...}` does not reliably.
- **Pick** with `select(n, ...)` (returns the n-th value and all after it).
- **Pack:** `local args = table.pack(...)` gives a table with field `n`. **Unpack:** `table.unpack(args, 1, args.n)` preserves nils.
- **Forward:** `return inner(...)`.
- Typed: `local function sum(...: number): number`. Generic packs: `<T...>(...: T...)`. See [[Luau Generics]].
- Common in Roblox for [[RemoteEvents]] (`OnServerEvent:Connect(function(player, ...)`) - validate every argument; never trust client input.

```lua
local function sum(...: number): number
    local total = 0
    for i = 1, select("#", ...) do
        total += select(i, ...)
    end
    return total
end
```

## Links
[[Luau Language]] - [[Luau Functions]] - [[Luau table Library]] - [[Luau Generics]] - [[Luau Error Handling]] - [[RemoteEvents]] - [[Roblox Wiki]]
