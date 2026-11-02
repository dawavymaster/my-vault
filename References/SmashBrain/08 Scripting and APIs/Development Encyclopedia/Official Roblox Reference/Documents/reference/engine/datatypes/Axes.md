---
title: Axes — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Axes.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Axes.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Axes

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Axes.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The `Axes` data type is for the [ArcHandles](../classes/ArcHandles.md) class to control which
rotation axes are currently enabled.


The [Axes](Axes.md) data type contains a set of enabled 3D axes, represented
as a bitmask. It is used by the [ArcHandles](../classes/ArcHandles.md) class through its
[Axes](../classes/ArcHandles.md) property to control which rotation arc handles
are visible.

[Axes](Axes.md) exposes three axis properties (`X`, `Y`, `Z`) and six face
properties (`Top`, `Bottom`, `Left`, `Right`, `Front`, `Back`). Because faces
map to their corresponding axis, face pairs always share the same value: `Top`
and `Bottom` both reflect the Y axis, `Left` and `Right` both reflect the X
axis, and `Front` and `Back` both reflect the Z axis.

```lua
-- Enable arc handles for the X and Y axes only
local arcHandles = Instance.new("ArcHandles")
arcHandles.Axes = Axes.new(Enum.Axis.X, Enum.Axis.Y)
```

Like most data types on Roblox, the [Axes](Axes.md) data type is immutable:
you cannot assign to its properties once created.


## Constructors

### Axes.new

Creates a new Axes using list of axes and/or faces. NormalIds (faces) are
converted to the corresponding axes.


Creates a new [Axes](Axes.md) from up to 6 [Axis](../enums/Axis.md) or [NormalId](../enums/NormalId.md)
values. Each [NormalId](../enums/NormalId.md) is converted to its corresponding axis (for
example, [NormalId.Top](../enums/NormalId.md) and [NormalId.Bottom](../enums/NormalId.md) both enable the Y
axis). Calling `Axes.new()` with no arguments returns an Axes with all
properties set to `false`.

```lua
-- Using Enum.Axis values
local axes = Axes.new(Enum.Axis.X, Enum.Axis.Z)
print(axes.X) -- true
print(axes.Y) -- false

-- Using Enum.NormalId values (converted to axes)
local axes2 = Axes.new(Enum.NormalId.Top, Enum.NormalId.Right)
print(axes2.Y) -- true (Top -> Y axis)
print(axes2.X) -- true (Right -> X axis)
```


**Parameters**

- axes (`Tuple`): Any combination of [Axis](../enums/Axis.md) and/or [NormalId](../enums/NormalId.md) values (up to 6)
specifying which axes to enable.


## Properties

### Axes.X

Whether the X axis is enabled.


Whether the X axis is enabled. Defaults to `false` when constructed via
`Axes.new()` with no arguments. This property is equivalent to both `Left`
and `Right`, which also reflect the X axis state.


**Type:** bool

### Axes.Y

Whether the Y axis is enabled.


Whether the Y axis is enabled. Defaults to `false` when constructed via
`Axes.new()` with no arguments. This property is equivalent to both `Top`
and `Bottom`, which also reflect the Y axis state.


**Type:** bool

### Axes.Z

Whether the Z axis is enabled.


Whether the Z axis is enabled. Defaults to `false` when constructed via
`Axes.new()` with no arguments. This property is equivalent to both
`Front` and `Back`, which also reflect the Z axis state.


**Type:** bool

### Axes.Top

Whether the top face is included.


Whether the top face is included. This corresponds to the positive Y
direction ([NormalId.Top](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) and is always equal to the `Y` property.
Defaults to `false`.


**Type:** bool

### Axes.Bottom

Whether the bottom face is included.


Whether the bottom face is included. This corresponds to the negative Y
direction ([NormalId.Bottom](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) and is always equal to the `Y`
property. Defaults to `false`.


**Type:** bool

### Axes.Left

Whether the left face is included.


Whether the left face is included. This corresponds to the negative X
direction ([NormalId.Left](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) and is always equal to the `X` property.
Defaults to `false`.


**Type:** bool

### Axes.Right

Whether the right face is included.


Whether the right face is included. This corresponds to the positive X
direction ([NormalId.Right](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) and is always equal to the `X` property.
Defaults to `false`.


**Type:** bool

### Axes.Back

Whether the back face is included.


Whether the back face is included. This corresponds to the positive Z
direction ([NormalId.Back](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) and is always equal to the `Z` property.
Defaults to `false`.


**Type:** bool

### Axes.Front

Whether the front face is included.


Whether the front face is included. This corresponds to the negative Z
direction ([NormalId.Front](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) and is always equal to the `Z` property.
Defaults to `false`.


**Type:** bool

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#axes) — 10 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
