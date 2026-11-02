---
title: Region3:ExpandToGrid — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Region3/methods/Region3:ExpandToGrid
owner: Region3
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Region3.yaml
source_sha256: 043aa7d9f82308af8dcae17a898e5b53fb02fac11cc192a4b9ce8250cdd8c4a4
member_sha256: 5ed6b228087eefb96e63a75d4395c925cb49b5ad0c47e195670f07b415dc0702
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Region3.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Region3:ExpandToGrid — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md) · [Owner symbol route](../../../Routes/Datatypes.md#region3) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Region3:ExpandToGrid(resolution: number) -> Region3
```

Expands the [Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md) to fit a grid based on the provided
resolution.

Expands the [Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md) based on the provided resolution and
returns the expanded [Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md) aligned to the [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md)
voxel grid.

### Parameters

**resolution** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The grid resolution to align the region bounds to, in studs. Must be a
positive number.

### Returns

**Result 1** — `Region3` — [Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md)

A new Region3 whose minimum bounds are floored and maximum bounds are
ceiled to the nearest multiple of `resolution`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Region3.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Region3#ExpandToGrid) · [Exact member record](../../../Records/Members/f2cc64af651706668ba0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
