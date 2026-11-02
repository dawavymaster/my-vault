---
title: BrickColor.new — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/BrickColor/constructors/BrickColor.new
owner: BrickColor
namespace: datatypes
kind: constructors
overloads: 4
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/BrickColor.yaml
source_sha256: 484973eaf9b9f51b9854d94c03db0185a6fd4e884ceecc60a89d5e7b579e9d8c
member_sha256: 8362f2402fc2479f94024e11118baf0269193918d1ac9f76afd29a5cd351e8db
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/BrickColor.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BrickColor.new — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) · [Owner symbol route](../../../Routes/Datatypes.md#brickcolor) · [Symbol home](../../../INDEX.md)

## Overload 1

### Declaration

```text
BrickColor.new(val: number)
```

Constructs a [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) from its numerical index.

Constructs a [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) from its numerical index (**Number** in
color reference table). If the provided number does not correspond to a
valid [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md), the constructor returns the default "Medium
stone grey".

### Parameters

**val** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The unique numerical index that identifies a brick color.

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
BrickColor.new(r: number, g: number, b: number)
```

Constructs the closest [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) that can be matched to the
specified RGB components.

Constructs the closest [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) that can be matched to the
specified RGB components, each between `0` and `1`. The match is
determined by finding the [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) whose color has the
smallest total distance (sum of absolute differences per channel) from the
given values across all known brick colors.

### Parameters

**r** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The red component of the desired color, between `0` and `1`.

**g** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The green component of the desired color, between `0` and `1`.

**b** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The blue component of the desired color, between `0` and `1`.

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
BrickColor.new(name: string)
```

Constructs a [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) from its name.

Constructs a [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) from its name, for example
`"Pastel Blue"`. The name must match one of the entries in the color table
exactly. If the name does not match a known [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md), the
constructor returns the default "Medium stone grey".

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The exact name of the brick color as listed in the color table.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Overload 4

### Declaration

```text
BrickColor.new(color: Color3)
```

Constructs the closest [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) that can be matched to the
specified [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md).

Constructs the closest [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) that can be matched to the
specified [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md). The match uses the same closest-color
algorithm as [BrickColor.new(r, g, b)](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md), comparing the
[Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md) against every known brick color and returning the one
with the smallest total channel distance.

### Parameters

**color** — `Color3` — [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md) to match against all known brick colors.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/BrickColor.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/BrickColor#new) · [Exact member record](../../../Records/Members/707282e9d7092d9e38bc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
