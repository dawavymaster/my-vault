---
title: Rect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Rect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Rect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Rect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Rect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A value that represents a two-dimensional rectangle.


**Rect** describes a rectangle on a 2D plane. It is constructed using two
corners, either two [Vector2](Vector2.md) positions or four numbers:

```lua
local rect1 = Rect.new(Vector2.new(10, 10), Vector2.new(80, 80))
local rect2 = Rect.new(10, 10, 80, 80)
```

This data type is used in the [ImageLabel.SliceCenter](../classes/ImageLabel.md) property which
determines the center area of a scaled image.


## Constructors

### Rect.new

Returns a new **Rect** with zero [Vector2](Vector2.md) positions.


Constructs a new **Rect** with two zero [Vector2](Vector2.md) positions.


### Rect.new

Returns a new **Rect** from the given [Vector2](Vector2.md) positions.


Constructs a new **Rect** given two [Vector2](Vector2.md) positions: `min` as
the top-left corner and `max` as the bottom-right corner.


**Parameters**

- min (`Vector2`): One corner of the rectangle as a [Vector2](Vector2.md). The constructor
computes the component-wise minimum of `min` and `max` to determine
the top-left corner.


- max (`Vector2`): The other corner of the rectangle as a [Vector2](Vector2.md). The
constructor computes the component-wise maximum of `min` and `max` to
determine the bottom-right corner.


### Rect.new

Returns a new **Rect** using the first and last two arguments as
coordinates for corners.


Constructs a new **Rect** using `minX` and `minY` as coordinates for the
top-left corner, and `maxX` and `maxY` as coordinates for the bottom-right
corner.


**Parameters**

- minX (`number`): The X coordinate of the top-left corner of the rectangle.


- minY (`number`): The Y coordinate of the top-left corner of the rectangle.


- maxX (`number`): The X coordinate of the bottom-right corner of the rectangle.


- maxY (`number`): The Y coordinate of the bottom-right corner of the rectangle.


## Properties

### Rect.Width

The width of the **Rect**.


The horizontal span of the rectangle, equal to `Max.X - Min.X`. This value
is always non-negative because the constructor normalizes the input
coordinates so that [Min](Rect.md) is component-wise less than or
equal to [Max](Rect.md). Defaults to `0` for a [Rect](Rect.md)
created with no arguments.


**Type:** number

### Rect.Height

The height of the **Rect**.


The vertical span of the rectangle, equal to `Max.Y - Min.Y`. This value
is always non-negative because the constructor normalizes the input
coordinates so that [Min](Rect.md) is component-wise less than or
equal to [Max](Rect.md). Defaults to `0` for a [Rect](Rect.md)
created with no arguments.


**Type:** number

### Rect.Min

The coordinates of the top-left corner.


The top-left corner of the rectangle as a [Vector2](Vector2.md). When you
construct a [Rect](Rect.md) with two positions, this property returns the
component-wise minimum of those positions regardless of the order they
were passed in. Defaults to `(0, 0)` for a [Rect](Rect.md) created with no
arguments.


**Type:** Vector2

### Rect.Max

The coordinates of the bottom-right corner.


The bottom-right corner of the rectangle as a [Vector2](Vector2.md). When you
construct a [Rect](Rect.md) with two positions, this property returns the
component-wise maximum of those positions regardless of the order they
were passed in. Defaults to `(0, 0)` for a [Rect](Rect.md) created with no
arguments.


**Type:** Vector2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#rect) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
