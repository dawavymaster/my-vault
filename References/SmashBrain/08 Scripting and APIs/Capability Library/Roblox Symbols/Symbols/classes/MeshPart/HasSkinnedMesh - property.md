---
title: MeshPart.HasSkinnedMesh — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MeshPart/properties/MeshPart.HasSkinnedMesh
owner: MeshPart
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MeshPart.yaml
source_sha256: b8d4dabea775a6de8916eed16d88304fdf4c3bb3225f7548b45eab18d7c71052
member_sha256: fd2b77959a6664ac005609bdc760181559e4e37576c2a87f3e4fae5ac0e0d7a8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MeshPart.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MeshPart.HasSkinnedMesh — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#meshpart) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [TriangleMeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TriangleMeshPart.md).

### Declaration

```text
MeshPart.HasSkinnedMesh: boolean
```

Indicates whether the mesh currently applied to the [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md)
contains skinning (bone and joint) data.

Indicates whether the mesh currently applied to the [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md)
contains skinning (bone and joint) data, such as a mesh authored with an
armature for skeletal deformation.

Defaults to `false`. The engine sets this automatically when a mesh is
loaded (`true` when the mesh data includes joints), so scripts cannot set
it.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Hidden"
  ],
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MeshPart.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MeshPart#HasSkinnedMesh) · [Exact member record](../../../Records/Members/ceef02c2cd46b9eca0cd.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
