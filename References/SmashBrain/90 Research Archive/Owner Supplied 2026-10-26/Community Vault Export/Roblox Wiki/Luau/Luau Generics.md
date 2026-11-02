> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Generics

Generics let functions and types work over any type while keeping the specific type information, using `<T>` parameters.

- **Generic function:** `local function first<T>(list: { T }): T? return list[1] end` - calling with `{ string }` returns `string?`.
- **Generic type alias:** `type Result<T> = { ok: true, value: T } | { ok: false, err: string }`.
- **Multiple params:** `type Map<K, V> = { [K]: V }`.
- **Defaults:** `type Signal<T = ()> = ...`.
- **Generic packs:** `<A...>` for varargs and multiple returns: `(f: (A...) -> R...)`.
- Explicit instantiation at call sites is limited; the checker infers `T` from arguments.
- Generic methods on [[Luau OOP Classes]] are harder to type; keep generics in utility modules.
- Good for: Signal classes, pools, Result types, `map`/`filter` helpers, typed remotes.

```lua
--!strict
local function map<T, U>(list: { T }, fn: (T) -> U): { U }
    local out = table.create(#list)
    for i, v in list do out[i] = fn(v) end
    return out
end
local names = map(game.Players:GetPlayers(), function(p) return p.Name end)
```

## Links
[[Luau Language]] - [[Luau Type Checking]] - [[Luau Type Annotations]] - [[Luau Type Functions]] - [[Luau Varargs]] - [[Luau Strict Mode]] - [[Roblox Wiki]]
