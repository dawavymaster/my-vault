---
title: SpecialMesh.MeshType — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SpecialMesh/properties/SpecialMesh.MeshType
owner: SpecialMesh
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SpecialMesh.yaml
source_sha256: 38a5b3338c0982902e1b7b35d3b5b7ebbb7ed1df9017ec675fabb8f851258037
member_sha256: 37a0177e507d399372cf434ef5017e567ad6d5200bbfe2d846489cdab8d49ba7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpecialMesh.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SpecialMesh.MeshType — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpecialMesh.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#specialmesh) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [FileMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FileMesh.md).

### Declaration

```text
SpecialMesh.MeshType: MeshType
```

Determines the type of mesh that will be applied to the [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md)
the [SpecialMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpecialMesh.md) is parented to.

The mesh that the [SpecialMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpecialMesh.md)object applies to the
[BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) depends on the MeshType property. A number of options are
available.

- **Brick** - A block shape, equivalent to a [BlockMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BlockMesh.md)
- **Cylinder** - A cylinder, identical to a [Part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md) with a
  [Part.Shape](../Part/Shape%20-%20property.md) of 'Cylinder'
- **FileMesh** - A user uploaded Mesh, equivalent to [FileMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FileMesh.md) that
  a texture can be applied to using the [FileMesh.TextureId](../FileMesh/TextureId%20-%20property.md)
  property
- **Head** - A character head shape
- **Sphere** - A sphere shape, similar to a [Part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md) with a
  [Part.Shape](../Part/Shape%20-%20property.md) of 'Ball' but can be freely resized on all axis
- **Wedge** - A wedge shape, identical to a [WedgePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WedgePart.md)
- **Torso** - A block with sloped sides, due to be deprecated

Note, each MeshType will scale differently when using
[DataModelMesh.Scale](../DataModelMesh/Scale%20-%20property.md), for more information on this please see the
page on [DataModelMesh.Scale](../DataModelMesh/Scale%20-%20property.md).

**Type:** `MeshType` — [MeshType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/MeshType.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Mesh-VertexColor"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpecialMesh.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SpecialMesh#MeshType) · [Exact member record](../../../Records/Members/029703e0db84724a210a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
