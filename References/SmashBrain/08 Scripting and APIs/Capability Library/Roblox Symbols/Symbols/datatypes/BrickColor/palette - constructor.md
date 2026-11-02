---
title: BrickColor.palette — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/BrickColor/constructors/BrickColor.palette
owner: BrickColor
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/BrickColor.yaml
source_sha256: 484973eaf9b9f51b9854d94c03db0185a6fd4e884ceecc60a89d5e7b579e9d8c
member_sha256: 2e6e5cb79032a23d2e5db9867a45fd862ee35a9c9fc98b84dec9478ef8b5f2dc
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/BrickColor.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BrickColor.palette — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) · [Owner symbol route](../../../Routes/Datatypes.md#brickcolor) · [Symbol home](../../../INDEX.md)

### Declaration

```text
BrickColor.palette(paletteValue: number)
```

Constructs a [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) from its palette index.

Constructs a [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) from its zero-based 128-color palette
index (**Palette Index** in color reference table). This is the same
palette shown in the Studio color picker. An error is thrown if the index
is out of bounds.

### Parameters

**paletteValue** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A zero-based index into the 128-color palette (`0` through `127`).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/BrickColor.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/BrickColor#palette) · [Exact member record](../../../Records/Members/6dae9687904eb9bd8f97.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
