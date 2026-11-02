---
title: EditableMesh:SetVertexFaceNormal — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EditableMesh/methods/EditableMesh:SetVertexFaceNormal
owner: EditableMesh
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EditableMesh.yaml
source_sha256: 651ee351f71685090ff2cd1583c46a71bf7e7dc20bef423a7b9e349ff05b5576
member_sha256: 3ca1a0b9b500f86611475bbdd17ee2bf8a9f891f4d38c8b1f79c9a91bf883df2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableMesh.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EditableMesh:SetVertexFaceNormal — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#editablemesh) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
EditableMesh:SetVertexFaceNormal(vertexId: int64, faceId: int64, normalId: int64) -> ()
```

Sets the normal ID of a vertex/face pair.

Sets the normal ID for a specific corner of a face, identified by the
vertex/face pair. This is equivalent to changing just one element of the
array set by [SetFaceNormals()](SetFaceNormals%20-%20method.md), and
is useful for creating or removing a hard edge at a single vertex without
affecting the other corners of the face.

### Parameters

**vertexId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Vertex ID.

**faceId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Face ID.

**normalId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Normal ID to set for the vertex/face pair.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "DynamicGeneration"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableMesh.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EditableMesh#SetVertexFaceNormal) · [Exact member record](../../../Records/Members/6bad51929b74f5ab8027.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
