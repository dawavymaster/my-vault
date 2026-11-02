---
title: TriangleMeshPart.MeshSize — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TriangleMeshPart/properties/TriangleMeshPart.MeshSize
owner: TriangleMeshPart
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TriangleMeshPart.yaml
source_sha256: ba418eb13e367621557b53df5ba89886e402a975a54443c3f8b29db740095333
member_sha256: fcc1c8d6a39e11dc4cbb1d66191d68dbe176f3fd3871cf42920475bbe6675912
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TriangleMeshPart.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TriangleMeshPart.MeshSize — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TriangleMeshPart.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#trianglemeshpart) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md).

### Declaration

```text
TriangleMeshPart.MeshSize: Vector3
```

The original size of the part's source mesh geometry, before any scaling
applied through [BasePart.Size](../BasePart/Size%20-%20property.md).

This read-only property reports the size of the part's mesh geometry when
it was loaded, as width, height, and depth in studs. It is not affected by
resizing the part through [BasePart.Size](../BasePart/Size%20-%20property.md), so dividing
[BasePart.Size](../BasePart/Size%20-%20property.md) by `MeshSize` gives the scale factor currently
applied to the mesh's visual and physical geometry.

**Type:** `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TriangleMeshPart.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TriangleMeshPart#MeshSize) · [Exact member record](../../../Records/Members/0a64cc7381368b1f385d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
