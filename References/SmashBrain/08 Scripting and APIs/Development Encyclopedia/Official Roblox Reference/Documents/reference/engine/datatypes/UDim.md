---
title: UDim — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/UDim.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/UDim.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UDim

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/UDim.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a one-dimensional value with two components, a relative scale and
an absolute offset.


The [UDim](UDim.md) data type represents a one-dimensional value with two
components: a relative scale and an absolute offset in logical pixels. At
evaluation time, the engine computes the final pixel value as
`Scale * referenceMeasurement + Offset`, where the reference measurement is
typically the size of a parent [GuiObject](../classes/GuiObject.md) along the corresponding axis.

UDim values appear individually in properties such as
[UICorner.CornerRadius](../classes/UICorner.md), [UIPadding.PaddingTop](../classes/UIPadding.md), and
[UIStroke.Thickness](../classes/UIStroke.md), or paired as a [UDim2](UDim2.md) for
two-dimensional sizing and positioning.

```lua
-- 50% of the parent plus 10 extra logical pixels
local dimension = UDim.new(0.5, 10)
```


## Constructors

### UDim.new

Returns a [UDim](UDim.md) from the given components.


Returns a new [UDim](UDim.md) from the given `Scale` and `Offset`
components. Both parameters are optional and default to `0` when omitted;
calling `UDim.new()` with no arguments produces a UDim equivalent to
`UDim.new(0, 0)`.

```lua
local fullScale = UDim.new(1, 0)    -- 100% of parent, no pixel offset
local fixedPixels = UDim.new(0, 200) -- 0% scale, 200 pixel offset
local mixed = UDim.new(0.5, 20)      -- 50% of parent plus 20 pixels
```


**Parameters**

- Scale (`number`): The relative scale component, expressed as a fraction of the reference
measurement (for example, `0.5` for 50% of the parent size along the
corresponding axis). Defaults to `0`.


- Offset (`number`): The absolute pixel offset added after the scale is applied. Stored as
an integer. Defaults to `0`.


## Properties

### UDim.Scale

The relative scale component of the [UDim](UDim.md).


The relative scale component of the [UDim](UDim.md), expressed as a
fraction of a reference measurement (typically the corresponding axis of a
parent [GuiObject](https://create.roblox.com/docs/reference/engine/classes/GuiObject.md%29). A value of `1` represents the full reference
measurement, `0.5` represents half, and `0` means the scale contributes
nothing to the resolved pixel value. Defaults to `0` when not specified in
the constructor. This property is read-only.


**Type:** number

### UDim.Offset

The absolute offset component of the [UDim](UDim.md).


The absolute offset component of the [UDim](UDim.md) in pixels. This value
is added to the resolved scale portion (`Scale * referenceMeasurement`) to
produce the final pixel measurement. The offset is stored as an integer.
Defaults to `0` when not specified in the constructor. This property is
read-only.


**Type:** number

## Math Operations

### +

Produces a [UDim](UDim.md) representing the sum of the two [UDim](UDim.md)
values.


Produces a [UDim](UDim.md) whose `Scale` is the sum of the two operands'
scales and whose `Offset` is the sum of their offsets. Each component is
added independently: `UDim.new(a.Scale + b.Scale, a.Offset + b.Offset)`.


**Operation:** +

**Type A:** UDim

**Type B:** UDim

**Return Type:** UDim

### -

Produces a [UDim](UDim.md) representing the difference between the two
[UDim](UDim.md) values.


Produces a [UDim](UDim.md) whose `Scale` is the difference of the two
operands' scales and whose `Offset` is the difference of their offsets.
Each component is subtracted independently:
`UDim.new(a.Scale - b.Scale, a.Offset - b.Offset)`.


**Operation:** -

**Type A:** UDim

**Type B:** UDim

**Return Type:** UDim

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#udim) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
