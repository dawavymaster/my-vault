> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ModuleScripts

A ModuleScript is reusable code that runs once when first `require`d and returns exactly one value (usually a table) that every requirer shares.

- **Return one value:** `return` a value that is not nil. Returning nothing errors on require. See [[Cyclic Module Require]].
- **Cached per environment:** the first `require` runs the module; later requires on the same side get the same table, including later edits to it. The server and each client have separate copies.
- **Cyclic requires** error with `Requested module was required recursively`. See [[Cyclic Module Require]].
- **Do not run on their own.** Something must `require` them. Shared code goes in `ReplicatedStorage`. Server-only code goes in `ServerScriptService` or `ServerStorage`.
- **State:** module-level locals are shared on that side. A top-level yield delays every requirer.
- Export types with `export type`. See [[Luau require Patterns]].
- Prefer modules over `_G` for sharing code.

```lua
-- ReplicatedStorage.Config
local Config = {}
Config.MaxPets = 50
function Config.GetPrice(tier: number): number
    return 100 * tier
end
return Config
```

## Links
[[Luau Language]] - [[Cyclic Module Require]] - [[Luau require Patterns]] - [[Luau Script Types]] - [[Luau OOP Classes]] - [[Client-Server Model]] - [[Rojo]] - [[Roblox Wiki]]
