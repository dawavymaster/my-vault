> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Type Refinement

Refinement is how the type checker narrows a broad type (like `Instance?` or `string | number`) to a specific one after a runtime check.

- **Truthiness:** `if x then` removes `nil` (and `false`) from `x`'s type.
- **Equality:** `if kind == "Sword" then` narrows a singleton union.
- **type / typeof:** `if typeof(v) == "Vector3" then`.
- **IsA:** `if inst:IsA("BasePart") then` makes `inst` a `BasePart`.
- **assert:** `assert(x, "missing")` refines for the rest of the scope.
- **Early return:** `if not x then return end` refines everything below.
- **`and`/`or`:** `x and x.Name` is refined on the right side.
- Refinements apply to locals; refining `a.b.c` property chains may not stick across function calls - copy into a local first.
- Combine with `unknown` for safe handling of remote or JSON data.

```lua
--!strict
local function describe(v: unknown): string
    if typeof(v) == "number" then
        return `num {v * 2}`
    elseif typeof(v) == "string" then
        return v:upper()
    end
    return "other"
end
```

## Links
[[Luau Language]] - [[Luau Type Checking]] - [[Luau Strict Mode]] - [[Luau typeof vs type]] - [[Luau nil and Truthiness]] - [[FindFirstChild and WaitForChild]] - [[Roblox Wiki]]
