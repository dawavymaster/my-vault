---
title: EditableMesh:SetVertexBoneWeights — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EditableMesh/methods/EditableMesh:SetVertexBoneWeights
owner: EditableMesh
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EditableMesh.yaml
source_sha256: 651ee351f71685090ff2cd1583c46a71bf7e7dc20bef423a7b9e349ff05b5576
member_sha256: bb20031cc38548791c05d57483e203071c4957803a5e82c2a83921344b68c4e7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableMesh.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EditableMesh:SetVertexBoneWeights — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#editablemesh) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
EditableMesh:SetVertexBoneWeights(vertexId: int64, boneWeights: Array) -> ()
```

Sets skinning blend weights for each bone associated with the vertex.

Sets skinning blend weights for each bone associated with the vertex.

Corresponds with the bone IDs used in
[SetVertexBones()](SetVertexBones%20-%20method.md). In other words,
[GetVertexBoneWeights(vertexId)\[i\]](GetVertexBoneWeights%20-%20method.md)
is the weight on this vertex for
[GetVertexBones(vertexId)\[i\]](GetVertexBones%20-%20method.md).

This method should be called after calling
[SetVertexBones()](SetVertexBones%20-%20method.md).

### Parameters

**vertexId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Vertex ID on which to set skinning blend weights.

**boneWeights** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Skinning blend weights to set on the vertex.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableMesh.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EditableMesh#SetVertexBoneWeights) · [Exact member record](../../../Records/Members/1aa0a448985cfe3eddc4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
