---
title: AssetService:CreateMeshPartAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AssetService/methods/AssetService:CreateMeshPartAsync
owner: AssetService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AssetService.yaml
source_sha256: 44605093ec1bbabbb7eecf9ffe139040bf3e4a77011fd78fe989f16e2b93c2c1
member_sha256: dc91dff1391070c698d5d36589bd7f6285cbf473a49f2ffb67b3c08d8eed018b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AssetService:CreateMeshPartAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AssetService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#assetservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AssetService:CreateMeshPartAsync(meshContent: Content, options: Dictionary = nil) -> MeshPart
```

Creates a new [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) with a specified mesh ID and an optional
table of fidelity values.

This method creates a [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) with a specified
[CollisionFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md),
[RenderFidelity](../MeshPart/RenderFidelity%20-%20property.md), and
[FluidFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md). Because
[MeshPart.MeshId](../MeshPart/MeshId%20-%20property.md) is read only, this method is for creating a mesh
with any mesh ID through scripts, without having to clone an existing
[MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md). It throws errors if creation fails.

### Parameters

**meshContent** — `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Reference to asset content stored externally or as an object within
the place, wrapping a single value of one of the supported
[ContentSourceType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ContentSourceType.md) values.

**options** — `Dictionary`

Default field: `"nil"`.

Options table containing one or more controls for the method:

- `CollisionFidelity` – The value of
  [CollisionFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) in the
  resulting part. Defaults to [CollisionFidelity.Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CollisionFidelity.md) if the
  option is absent or the `options` table is `nil`.
- `RenderFidelity` – The value of
  [RenderFidelity](../MeshPart/RenderFidelity%20-%20property.md) in the resulting
  part. Defaults to [RenderFidelity.Automatic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RenderFidelity.md) if the option is
  absent or the `options` table is `nil`.
- `FluidFidelity` – The value of
  [FluidFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) in the resulting part.
  Defaults to [FluidFidelity.Automatic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FluidFidelity.md) if the option is absent
  or the `options` table is `nil`.

### Returns

**Result 1** — `MeshPart` — [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md)

The new [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) with the specified mesh and fidelity settings
applied.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AssetService#CreateMeshPartAsync) · [Exact member record](../../../Records/Members/c370cfa87bbeaac47aec.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
