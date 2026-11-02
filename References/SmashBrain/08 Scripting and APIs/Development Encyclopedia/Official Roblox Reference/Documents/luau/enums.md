---
title: Enums — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: luau/enums.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/luau/enums.md
license: CC-BY-4.0 prose; MIT code samples
---

# Enums

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/luau/enums.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Enums are not a [built-in Luau type](https://luau.org/typecheck#builtin-types) and they exist only in Roblox, but they're conceptually similar to other Luau data types and are something you'll work with frequently in Roblox development.



The **enumeration** data type, or [Enum](../reference/engine/datatypes/Enum.md), is a fixed list of items. You can access enums through the global object called [Enum](../reference/engine/datatypes/Enum.md). For a full list and their respective items, see [Enums](../reference/engine/enums.md).

## Enum items

To get all items of an enum, call the [GetEnumItems()](../reference/engine/datatypes/Enum.md) method on it. The following code sample demonstrates how to call [GetEnumItems()](../reference/engine/datatypes/Enum.md) on the [PartType](../reference/engine/enums/PartType.md) enum.

```lua
local partTypes = Enum.PartType:GetEnumItems()

for index, enumItem in partTypes do
	print(enumItem)
end

--[[
	Enum.PartType.Ball
	Enum.PartType.Block
	Enum.PartType.Cylinder
	Enum.PartType.Wedge
	Enum.PartType.CornerWedge
]]
```

## Data type

The [EnumItem](../reference/engine/datatypes/EnumItem.md) is the data type for items in enums. An [EnumItem](../reference/engine/datatypes/EnumItem.md) has three properties:

- `Name` — The name of the [EnumItem](../reference/engine/datatypes/EnumItem.md).
- `Value` — The numerical index of the [EnumItem](../reference/engine/datatypes/EnumItem.md).
- `EnumType` — The parent [Enum](../reference/engine/datatypes/Enum.md) of the [EnumItem](../reference/engine/datatypes/EnumItem.md).

Some properties of objects can only be items of certain enums. For example, the [Shape](../reference/engine/classes/Part.md) property of a [Part](../reference/engine/classes/Part.md) object is an item of the [PartType](../reference/engine/enums/PartType.md) enum. The following code sample demonstrates how to print the properties of the [PartType.Cylinder](../reference/engine/enums/PartType.md) enum item.

```lua
print(Enum.PartType.Cylinder.Name) --> "Cylinder"
print(Enum.PartType.Cylinder.Value) --> 2
print(Enum.PartType.Cylinder.EnumType) --> PartType
```

To assign an [EnumItem](../reference/engine/datatypes/EnumItem.md) as the value of a property, use the full [Enum](../reference/engine/datatypes/Enum.md) declaration. You can also use the item's [Name](../reference/engine/datatypes/EnumItem.md) property as a string.

```lua
local Workspace = game:GetService("Workspace")

local part = Instance.new("Part") -- Create a new part

part.Shape = Enum.PartType.Cylinder -- By full enum item declaration (best practice)
part.Shape = "Cylinder" -- By enum item's name as a string

part.Parent = Workspace
```

Related: [Subject index](../../Indexes/luau.md) · [Reference home](../../INDEX.md)
