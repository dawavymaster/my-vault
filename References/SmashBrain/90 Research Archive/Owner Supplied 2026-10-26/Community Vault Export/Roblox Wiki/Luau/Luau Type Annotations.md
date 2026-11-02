> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Type Annotations

Annotations use `name: Type` syntax to tell the [[Luau Type Checking|type checker]] what a value should be.

- **Variables:** `local hp: number = 100`.
- **Functions:** `local function f(a: string, b: number?): boolean`.
- **Multiple returns:** `(): (number, string)`.
- **Optional:** `T?` means `T | nil`.
- **Unions / intersections:** `string | number`, `A & B`.
- **Singletons:** `type Dir = "Left" | "Right"`.
- **Tables:** `{ number }` (array), `{ [string]: number }` (map), `{ name: string, age: number }` (record).
- **Functions as types:** `(number) -> string`.
- **Aliases:** `type Pet = { name: string }`; `export type` shares it from a [[ModuleScripts|ModuleScript]] (`Module.Pet`).
- **Cast:** `value :: Type` (only between compatible types; use `:: any` as an escape hatch).
- **typeof in types:** `type T = typeof(someValue)`.
- **Read-only fields** (new solver): `{ read id: number }`.

```lua
export type Item = { id: string, price: number, tags: { string }? }
local function total(items: { Item }): number
    local sum = 0
    for _, it in items do sum += it.price end
    return sum
end
```

## Links
[[Luau Language]] - [[Luau Type Checking]] - [[Luau Strict Mode]] - [[Luau Generics]] - [[Luau Type Refinement]] - [[ModuleScripts]] - [[Roblox Wiki]]
