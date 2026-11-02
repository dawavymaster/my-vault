---
title: UDim2 — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/UDim2.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/UDim2.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UDim2

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/UDim2.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a two-dimensional value where each dimension is composed of a
relative scale and an absolute offset.


The [UDim2](UDim2.md) data type represents a two-dimensional value where each
dimension is composed of a relative scale and an absolute offset in logical
pixels. It is a combination of two [UDim](UDim.md) data types representing the
**X** and **Y** dimensions. The most common usages for [UDim2](UDim2.md) are
setting the [Size](../classes/GuiObject.md) and
[Position](../classes/GuiObject.md) of [GuiObjects](../classes/GuiObject.md).

```lua
local guiObject = Instance.new("Frame")
guiObject.Size = UDim2.new(0, 300, 1, 0)  -- 300 logical pixels wide; full height of parent
guiObject.Position = UDim2.new(0, 50, 0, 0)  -- 50 logical pixels from the left
print(guiObject.Size) --> {0, 300}, {1, 0}
```


## Constructors

### UDim2.new

Returns a new [UDim2](UDim2.md) with the coordinates of two zero
[UDim](UDim.md) components representing each axis.


Returns a new [UDim2](UDim2.md) with both dimensions set to zero —
equivalent to `UDim2.new(0, 0, 0, 0)`. All four components (X scale, X
offset, Y scale, Y offset) default to `0`.


### UDim2.new

Returns a new [UDim2](UDim2.md) given the coordinates of the two
[UDim](UDim.md) components representing each axis.


Returns a new [UDim2](UDim2.md) from four numbers that define both axes.
Each pair of arguments defines one dimension: `xScale` and `xOffset` for
the horizontal (**X**) axis, then `yScale` and `yOffset` for the vertical
(**Y**) axis. Scale is a relative fraction of the parent container's size
(typically between `0` and `1`), while offset is an absolute logical pixel
value added after scaling. All parameters default to `0`.

```lua
-- 50% width + 20 logical pixels padding, full height
local size = UDim2.new(0.5, 20, 1, 0)
```


**Parameters**

- xScale (`number`): The **X** dimension scale.


- xOffset (`number`): The **X** dimension offset.


- yScale (`number`): The **Y** dimension scale.


- yOffset (`number`): The **Y** dimension offset.


### UDim2.new

Returns a new [UDim2](UDim2.md) from the given [UDim](UDim.md) objects
representing the **X** and **Y** dimensions, respectively.


Constructs a [UDim2](UDim2.md) by composing two [UDim](UDim.md) values
directly. The first argument becomes the horizontal dimension (accessible
via `.X` or `.Width`) and the second becomes the vertical dimension
(accessible via `.Y` or `.Height`).

```lua
local x = UDim.new(0.5, 10)
local y = UDim.new(1, 0)
local size = UDim2.new(x, y)  -- equivalent to UDim2.new(0.5, 10, 1, 0)
```


**Parameters**

- x (`UDim`): The [UDim](UDim.md) for the horizontal (**X**) axis.


- y (`UDim`): The [UDim](UDim.md) for the vertical (**Y**) axis.


### UDim2.fromScale

Returns a new [UDim2](UDim2.md) with the given scale components and no
offsets.


Returns a new [UDim2](UDim2.md) with the given scalar coordinates and no
offsets. Equivalent to:

```lua
local xScale, yScale = 0.5, 0.25
print(UDim2.fromScale(xScale, yScale) == UDim2.new(xScale, 0, yScale, 0)) --> true
```


**Parameters**

- xScale (`number`): The relative scale for the horizontal (**X**) axis.


- yScale (`number`): The relative scale for the vertical (**Y**) axis.


### UDim2.fromOffset

Returns a new [UDim2](UDim2.md) with the given offset components and no
scaling.


Returns a new [UDim2](UDim2.md) with the given offset coordinates and no
scaling. Equivalent to:

```lua
local xOffset, yOffset = 100, 50
print(UDim2.fromOffset(xOffset, yOffset) == UDim2.new(0, xOffset, 0, yOffset)) --> true
```


**Parameters**

- xOffset (`number`): The absolute logical pixel offset for the horizontal (**X**) axis.


- yOffset (`number`): The absolute logical pixel offset for the vertical (**Y**) axis.


## Properties

### UDim2.X

The **X** dimension scale and offset of the [UDim2](UDim2.md).


The [UDim](UDim.md) component for the horizontal axis. The returned
[UDim](UDim.md) has a `.Scale` (relative fraction) and `.Offset` (absolute
logical pixels). This property is equivalent to [UDim2.Width](UDim2.md).

```lua
local pos = UDim2.new(0.5, 10, 1, 0)
print(pos.X.Scale)   -- 0.5
print(pos.X.Offset)  -- 10
```


**Type:** UDim

### UDim2.Y

The **Y** dimension scale and offset of the [UDim2](UDim2.md).


The [UDim](UDim.md) component for the vertical axis. The returned
[UDim](UDim.md) has a `.Scale` (relative fraction) and `.Offset` (absolute
logical pixels). This property is equivalent to [UDim2.Height](UDim2.md).

```lua
local pos = UDim2.new(0.5, 10, 1, 0)
print(pos.Y.Scale)   -- 1
print(pos.Y.Offset)  -- 0
```


**Type:** UDim

### UDim2.Width

The **X** dimension scale and offset of the [UDim2](UDim2.md).


A synonym for [UDim2.X](UDim2.md). Returns the [UDim](UDim.md) component
for the horizontal axis, containing both `.Scale` and `.Offset`.


**Type:** UDim

### UDim2.Height

The **Y** dimension scale and offset of the [UDim2](UDim2.md).


A synonym for [UDim2.Y](UDim2.md). Returns the [UDim](UDim.md) component
for the vertical axis, containing both `.Scale` and `.Offset`.


**Type:** UDim

## Methods

### UDim2:Lerp

Returns a [UDim2](UDim2.md) interpolated linearly between the value and the
given goal.


Returns a [UDim2](UDim2.md) interpolated linearly between this
[UDim2](UDim2.md) and the given `goal`. The `alpha` value should be a
number between `0` and `1`.


**Parameters**

- goal (`UDim2`): The target [UDim2](UDim2.md) to interpolate toward.


- alpha (`number`): A value between `0` (returns this UDim2) and `1` (returns `goal`)
controlling the interpolation.


**Returns**

- result (`UDim2`): A [UDim2](UDim2.md) where each axis is independently interpolated
between this value and `goal` by the fraction `alpha`.


## Math Operations

### +

Produces a [UDim2](UDim2.md) with components that are the sum of the
respective components of the two [UDim2](UDim2.md) objects.


Adds both the scale and offset of each axis independently: the result's X
scale is the sum of both X scales, the result's X offset is the sum of
both X offsets, and likewise for Y.

```lua
local a = UDim2.new(0.5, 10, 0, 20)
local b = UDim2.new(0.25, 5, 1, 0)
local c = a + b  -- UDim2.new(0.75, 15, 1, 20)
```


**Operation:** +

**Type A:** UDim2

**Type B:** UDim2

**Return Type:** UDim2

### -

Produces a [UDim2](UDim2.md) with components that are the difference of the
respective components of the two [UDim2](UDim2.md) objects.


Subtracts both the scale and offset of each axis independently: the
result's X scale is the first X scale minus the second, the result's X
offset is the first X offset minus the second, and likewise for Y.

```lua
local a = UDim2.new(1, 100, 1, 50)
local b = UDim2.new(0.5, 30, 0, 10)
local c = a - b  -- UDim2.new(0.5, 70, 1, 40)
```


**Operation:** -

**Type A:** UDim2

**Type B:** UDim2

**Return Type:** UDim2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#udim2) — 10 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
