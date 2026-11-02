---
title: AlignPosition.ApplyAtCenterOfMass — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AlignPosition/properties/AlignPosition.ApplyAtCenterOfMass
owner: AlignPosition
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AlignPosition.yaml
source_sha256: 383d1b2073cb2b6d13cdc3678c33077c0c0f4335aa86e8b8c4818b7dd3242770
member_sha256: e7f8c3f7776aa7ec473bad06c8e18d7db4e2e752608a3d1d09cc249ef3712b7b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AlignPosition.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AlignPosition.ApplyAtCenterOfMass — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AlignPosition.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#alignposition) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
AlignPosition.ApplyAtCenterOfMass: boolean
```

Whether force is applied to the parent of
[Attachment0](../Constraint/Attachment0%20-%20property.md) at that attachment's location,
or at the parents' center of mass.

When `false` (default), force is applied to the parent of
[Attachment0](../Constraint/Attachment0%20-%20property.md) at that attachment's location,
meaning that if the parent's center of mass is not aligned with the
direction of the force, torque will be applied as well as force. When
`true`, force is applied at the parents' center of mass.

**Type:** `boolean`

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
  "category": "AlignPosition",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Physics"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AlignPosition.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AlignPosition#ApplyAtCenterOfMass) · [Exact member record](../../../Records/Members/7af17072ebda51a2b8c4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
