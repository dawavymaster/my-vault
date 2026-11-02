> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Inheritance

Inheritance in Luau chains metatables: the subclass table's own metatable has `__index` pointing at the base class.

- **Setup:** `setmetatable(Sub, { __index = Base })` and `Sub.__index = Sub`.
- **Constructor:** call `Base.new(...)` then re-`setmetatable` the result to `Sub`.
- **Super calls:** `Base.Method(self, ...)` (dot, passing `self` explicitly).
- Lookups walk instance -> Sub -> Base; deep chains are slower and hard to type.
- **Typing** inherited classes in strict mode is awkward; many teams prefer composition (an object holding other objects) or shared helper functions.
- Roblox Instances have their own class tree (`Part` is a `BasePart` is a `PVInstance` is an `Instance`); `:IsA("BasePart")` checks it. That is separate from Luau tables.

```lua
local Base = require(script.Parent.Pet)
local FlyingPet = setmetatable({}, { __index = Base })
FlyingPet.__index = FlyingPet

function FlyingPet.new(name)
    local self = setmetatable(Base.new(name), FlyingPet)
    self.altitude = 10
    return self
end

function FlyingPet:LevelUp()
    Base.LevelUp(self)
    self.altitude += 1
end
```

## Links
[[Luau Language]] - [[Luau OOP Classes]] - [[Metatables]] - [[Luau __index and __newindex]] - [[ModuleScripts]] - [[BaseParts]] - [[Roblox Wiki]]
