---
title: MeshPart.MeshContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MeshPart/properties/MeshPart.MeshContent
owner: MeshPart
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MeshPart.yaml
source_sha256: b8d4dabea775a6de8916eed16d88304fdf4c3bb3225f7548b45eab18d7c71052
member_sha256: d6bef8c654aeffcc786103d44ad7abba0972765771584f4dfaaeb8d515f1fc29
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MeshPart.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MeshPart.MeshContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#meshpart) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [TriangleMeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TriangleMeshPart.md).

### Declaration

```text
MeshPart.MeshContent: Content
```

The mesh that is displayed on the [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md). Supports
[asset URIs](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/assets/index.md) and
[EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) objects.

The mesh that is displayed on the [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md). Supports
[asset URIs](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/assets/index.md) and
[EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) objects.

Note that this property cannot be changed directly by scripts, as the
collision geometry of the mesh cannot be recomputed in real time. See
[AssetService:CreateMeshPartAsync()](../AssetService/CreateMeshPartAsync%20-%20method.md) as a method to create a new
[MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) from a given [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) with a specified
[CollisionFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md).
[MeshPart:ApplyMesh()](ApplyMesh%20-%20method.md) can be used to overwrite the
[MeshContent](MeshContent%20-%20property.md),
[TextureContent](TextureContent%20-%20property.md), and collision geometry of
an existing [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md).

**Type:** `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "NotAccessibleSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Appearance",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MeshPart.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MeshPart#MeshContent) · [Exact member record](../../../Records/Members/929ff7d3382d1ce845f6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
