> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau OOP Classes

Luau has no `class` keyword; classes are built from a table of methods plus a metatable whose `__index` points to it.

- **Pattern:** `Class.__index = Class`; a `new` constructor does `setmetatable({}, Class)`.
- **Methods** use `:` so `self` is passed automatically.
- Usually one class per [[ModuleScripts|ModuleScript]], returned at the end.
- **Cleanup:** give objects a `Destroy` method that disconnects connections and destroys created Instances (see [[Instance Destroy and Cleanup]]).
- **Typed classes:** `export type Pet = typeof(setmetatable({} :: { name: string }, Pet))`.
- **Composition** over deep [[Luau Inheritance]] keeps code simple.
- Plain functions + data tables are often enough; do not force OOP.

```lua
local Pet = {}
Pet.__index = Pet

function Pet.new(name: string)
    local self = setmetatable({}, Pet)
    self.name = name
    self.level = 1
    return self
end

function Pet:LevelUp()
    self.level += 1
end

return Pet
```

## Links
[[Luau Language]] - [[Metatables]] - [[Luau __index and __newindex]] - [[Luau Inheritance]] - [[ModuleScripts]] - [[Luau Type Annotations]] - [[Luau Functions]] - [[Roblox Wiki]]
