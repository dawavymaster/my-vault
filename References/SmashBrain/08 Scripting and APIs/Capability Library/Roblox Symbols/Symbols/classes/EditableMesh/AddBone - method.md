---
title: EditableMesh:AddBone — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EditableMesh/methods/EditableMesh:AddBone
owner: EditableMesh
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EditableMesh.yaml
source_sha256: 651ee351f71685090ff2cd1583c46a71bf7e7dc20bef423a7b9e349ff05b5576
member_sha256: 721024f5258d92455e0cab37de2cbe698b5e2c300e1fef7b93f3a7b137022494
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableMesh.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EditableMesh:AddBone — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#editablemesh) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
EditableMesh:AddBone(boneProperties: Dictionary) -> int64
```

Adds a new bone and returns a bone ID.

Adds a new bone to the mesh and returns a bone ID that persists across
topology changes. An error is thrown if the bone name is already in use,
the parent ID is invalid, or the mesh already contains the maximum number
of bones.

### Parameters

**boneProperties** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Options table containing bone parameters:

- `Name` — A string that specifies the bone name. Note that all bone
  names in a mesh must be unique, and the maximum length is 100
  characters.
- `ParentId` — Optional bone ID of the new bone's parent.
- `CFrame` — Initial [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) of the bone in the bind pose of
  the mesh, in the mesh's local space.
- `Virtual` — Boolean that specifies whether this bone is virtual.
  Virtual bones can only be bound to a [FaceControls](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FaceControls.md) instance.

### Returns

**Result 1** — `int64`

Bone ID of the new bone.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableMesh.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EditableMesh#AddBone) · [Exact member record](../../../Records/Members/fd86473b39def4e0a061.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
