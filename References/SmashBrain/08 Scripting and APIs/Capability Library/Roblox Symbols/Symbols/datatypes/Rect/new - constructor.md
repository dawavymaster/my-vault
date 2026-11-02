---
title: Rect.new — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Rect/constructors/Rect.new
owner: Rect
namespace: datatypes
kind: constructors
overloads: 3
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Rect.yaml
source_sha256: 7a8e30ff88b06e8f928b9f1a772fd89f1160cd00c9ecbcc54aab7ebfd137a2d5
member_sha256: 98544ddf34f2e759ab4b2d664b345292b09c149a245679dd4ae5b88507254e68
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Rect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Rect.new — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Rect.md) · [Owner symbol route](../../../Routes/Datatypes.md#rect) · [Symbol home](../../../INDEX.md)

## Overload 1

### Declaration

```text
Rect.new()
```

Returns a new **Rect** with zero [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) positions.

Constructs a new **Rect** with two zero [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) positions.

### Parameters

The upstream declaration lists no parameters.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Overload 2

### Declaration

```text
Rect.new(min: Vector2, max: Vector2)
```

Returns a new **Rect** from the given [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) positions.

Constructs a new **Rect** given two [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) positions: `min` as
the top-left corner and `max` as the bottom-right corner.

### Parameters

**min** — `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

One corner of the rectangle as a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md). The constructor
computes the component-wise minimum of `min` and `max` to determine
the top-left corner.

**max** — `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The other corner of the rectangle as a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md). The
constructor computes the component-wise maximum of `min` and `max` to
determine the bottom-right corner.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Overload 3

### Declaration

```text
Rect.new(minX: number, minY: number, maxX: number, maxY: number)
```

Returns a new **Rect** using the first and last two arguments as
coordinates for corners.

Constructs a new **Rect** using `minX` and `minY` as coordinates for the
top-left corner, and `maxX` and `maxY` as coordinates for the bottom-right
corner.

### Parameters

**minX** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The X coordinate of the top-left corner of the rectangle.

**minY** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The Y coordinate of the top-left corner of the rectangle.

**maxX** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The X coordinate of the bottom-right corner of the rectangle.

**maxY** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The Y coordinate of the bottom-right corner of the rectangle.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Rect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Rect#new) · [Exact member record](../../../Records/Members/1fd524c5bc14c5e16751.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
