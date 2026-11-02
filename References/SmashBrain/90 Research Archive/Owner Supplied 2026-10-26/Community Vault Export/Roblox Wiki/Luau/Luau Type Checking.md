> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Type Checking

Luau has a gradual static type checker that analyses scripts in Studio and tooling without changing runtime behaviour.

- **Modes** on the first line: `--!nocheck` checks nothing. `--!nonstrict` checks only explicit annotations, and an unannotated variable is `any`. `--!strict` checks inferred and annotated types. Checked 2026-10-22 on [type checking](https://create.roblox.com/docs/luau/type-checking).
- `Workspace.LuauTypeCheckMode` is the place default: `Default`, `NoCheck`, `Nonstrict`, or `Strict`. `Default` means the engine default, and the enum does not name which mode that is. A first-line comment overrides it. See [[Luau Strict Mode]].
- **Inference:** most types are inferred; you annotate function signatures and public data. See [[Luau Type Annotations]].
- **Gradual:** `any` switches checking off for a value; `unknown` must be refined before use.
- **Refinement** narrows types after checks like `if x then`, `typeof(x) == "string"`, `x:IsA("Part")`. See [[Luau Type Refinement]].
- **Generics** and **type functions**: [[Luau Generics]], [[Luau Type Functions]].
- **Roblox-aware:** knows Instance classes, properties, services and Enum types.
- **Runtime:** types are erased; they do not validate remote data. Still check inputs on the server ([[Server Authority]]).
- Roblox has been rolling out a **new type solver** (better inference, read-only props, type functions); some older code needs small fixes.
- External tools: luau-lsp and [[Rojo]] workflows use the same checker.

```lua
--!strict
local function heal(h: Humanoid, amount: number)
    h.Health = math.min(h.Health + amount, h.MaxHealth)
end
```

## Links
[[Luau Language]] - [[Luau Strict Mode]] - [[Luau Type Annotations]] - [[Luau Generics]] - [[Luau Type Refinement]] - [[Luau Type Functions]] - [[Rojo]] - [[Roblox Wiki]]
