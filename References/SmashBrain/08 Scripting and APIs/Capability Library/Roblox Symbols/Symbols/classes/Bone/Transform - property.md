---
title: Bone.Transform — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Bone/properties/Bone.Transform
owner: Bone
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Bone.yaml
source_sha256: 1e21699297ab684e64ed80bf5d802eac83c8c03a01bd61ab1463fed4da05e774
member_sha256: ee839150609bede57da9ae902d9b57d9430e49c0947f16291ef5e80f599f6977
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Bone.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Bone.Transform — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Bone.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#bone) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Attachment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md).

### Declaration

```text
Bone.Transform: CFrame
```

Determines the current animated offset of the bone in its local space.

**Transform** determines the current animated offset of the bone relative
to its [CFrame](../Attachment/CFrame%20-%20property.md). This property is set by Roblox
when animations on skinned meshes are played, although it can be
manipulated manually in a manner similar to [Motor6D.Transform](../Motor6D/Transform%20-%20property.md).

See also:

- [Motor6D.Transform](../Motor6D/Transform%20-%20property.md), a property which plays a similar role in
  character rig animation
- [TransformedCFrame](TransformedCFrame%20-%20property.md) and
  [TransformedWorldCFrame](TransformedWorldCFrame%20-%20property.md), whose values
  are partially determined by this property

**Type:** `CFrame` — [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Transform",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": [
    "Basic",
    "Animation"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Bone.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Bone#Transform) · [Exact member record](../../../Records/Members/333f444887c247980f0a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
