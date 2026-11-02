---
title: Faces — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Faces.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Faces.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Faces

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Faces.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A data type containing six booleans, each representing a face of a
[BasePart](../classes/BasePart.md).


The [Faces](Faces.md) data type contains six booleans representing whether a
feature is enabled for each face ([NormalId](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) of a Part. In other words,
this contains a boolean for each axes (X/Y/Z) in both directions
(positive/negative). The [Handles](../classes/Handles.md) object uses this data type to enable
whether a direction has a visible handle on a Part's face.

```lua
local handles = Instance.new("Handles")
handles.Faces = Faces.new(Enum.NormalId.Front, Enum.NormalId.Left)
```

Like most data types on Roblox, the `Faces` data type is immutable and you
cannot assign to its properties once created.


## Constructors

### Faces.new

Returns a `Faces` with the corresponding face of each passed
[NormalId](../enums/NormalId.md) as `true`.


Creates a new `Faces` given some number of [NormalId](../enums/NormalId.md) as arguments.
Each [NormalId](../enums/NormalId.md) provided indicates the property of the same name in
the new `Faces` will be `true`.

- The [table.unpack()](../libraries/table.md) function can be used to unpack a table of
  NormalId to be included.
- Passing values that are not a [NormalId](../enums/NormalId.md) will do nothing; they are
  ignored silently.


**Parameters**

- normalIds... (`Tuple`): Any number of [NormalId](../enums/NormalId.md) values indicating which faces to enable
in the new `Faces`.


## Properties

### Faces.Top

Whether the top face is included.


Whether the top face (positive **Y** direction, corresponding to
[NormalId.Top](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) is included in this [Faces](Faces.md) value. Defaults
to `false` when [NormalId.Top](../enums/NormalId.md) is not passed to the
[Faces.new()](Faces.md) constructor.


**Type:** bool

### Faces.Bottom

Whether the bottom face is included.


Whether the bottom face (negative **Y** direction, corresponding to
[NormalId.Bottom](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) is included in this [Faces](Faces.md) value.
Defaults to `false` when [NormalId.Bottom](../enums/NormalId.md) is not passed to the
[Faces.new()](Faces.md) constructor.


**Type:** bool

### Faces.Left

Whether the left face is included.


Whether the left face (negative **X** direction, corresponding to
[NormalId.Left](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) is included in this [Faces](Faces.md) value. Defaults
to `false` when [NormalId.Left](../enums/NormalId.md) is not passed to the
[Faces.new()](Faces.md) constructor.


**Type:** bool

### Faces.Right

Whether the right face is included.


Whether the right face (positive **X** direction, corresponding to
[NormalId.Right](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) is included in this [Faces](Faces.md) value.
Defaults to `false` when [NormalId.Right](../enums/NormalId.md) is not passed to the
[Faces.new()](Faces.md) constructor.


**Type:** bool

### Faces.Back

Whether the back face is included.


Whether the back face (positive **Z** direction, corresponding to
[NormalId.Back](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) is included in this [Faces](Faces.md) value. Defaults
to `false` when [NormalId.Back](../enums/NormalId.md) is not passed to the
[Faces.new()](Faces.md) constructor.


**Type:** bool

### Faces.Front

Whether the front face is included.


Whether the front face (negative **Z** direction, corresponding to
[NormalId.Front](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) is included in this [Faces](Faces.md) value.
Defaults to `false` when [NormalId.Front](../enums/NormalId.md) is not passed to the
[Faces.new()](Faces.md) constructor.


**Type:** bool

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#faces) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
