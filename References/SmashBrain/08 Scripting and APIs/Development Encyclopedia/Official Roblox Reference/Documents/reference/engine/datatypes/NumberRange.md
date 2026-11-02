---
title: NumberRange — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/NumberRange.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/NumberRange.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NumberRange

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/NumberRange.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a range of numbers.


The [NumberRange](NumberRange.md) represents a range of numbers.

`NumberRange` stores its [NumberRange.Min](NumberRange.md) and
[NumberRange.Max](NumberRange.md) values as 32-bit floating-point numbers. Very large
numbers or numbers requiring high decimal precision may lose accuracy.


## Constructors

### NumberRange.new

Returns a new [NumberRange](NumberRange.md) with the minimum and maximum set to
the `value`.


Returns a new [NumberRange](NumberRange.md) with the minimum and maximum set to
the `value`.


**Parameters**

- value (`number`): The number that both the minimum and maximum of the range are set to.


### NumberRange.new

Returns a new [NumberRange](NumberRange.md) with the provided `minimum` and
`maximum`.


Returns a new [NumberRange](NumberRange.md) with the provided `minimum` and
`maximum`. The `minimum` must be less than or equal to `maximum`.


**Parameters**

- minimum (`number`): The lower bound of the range.


- maximum (`number`): The upper bound of the range.


## Properties

### NumberRange.Min

The minimum value of the [NumberRange](NumberRange.md).


The minimum value of the [NumberRange](NumberRange.md), always less than or equal
to the maximum.


**Type:** number

### NumberRange.Max

The maximum value of the [NumberRange](NumberRange.md).


The maximum value of the [NumberRange](NumberRange.md), always greater than or
equal to the minimum.


**Type:** number

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#numberrange) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
