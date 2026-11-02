> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Type Functions

Type functions compute new types from other types at check time; Luau ships built-in ones and (with the new type solver) lets you write your own with `type function`.

- **Built-ins:** `keyof<T>` (union of key names), `index<T, K>` (type of a field), `rawkeyof`, `rawget`, `setmetatable<T, M>`, `getmetatable<T>`.
- **User-defined:** `type function Name(t) ... end` runs Luau code in the checker using the `types` library (`types.singleton`, `types.newtable`, `types.unionof`, `types.optional`, `t:properties()`, `t:is("table")`).
- They run only during analysis; they cannot touch game state or Instances.
- Useful for deriving types: Partial records, key unions for enums, remote payload shapes.
- Requires the new type solver; check that it is enabled in your Studio/tooling.
- Keep them small - errors inside type functions are reported at the use site and can be confusing.

```lua
type Stats = { speed: number, power: number }
type StatName = keyof<Stats>            -- "speed" | "power"
type SpeedT = index<Stats, "speed">     -- number

type function Partial(t)
    local out = types.newtable()
    for key, prop in t:properties() do
        out:setproperty(key, types.optional(prop.read))
    end
    return out
end
```

## Links
[[Luau Language]] - [[Luau Type Checking]] - [[Luau Generics]] - [[Luau Type Annotations]] - [[Luau Strict Mode]] - [[Roblox Wiki]]
