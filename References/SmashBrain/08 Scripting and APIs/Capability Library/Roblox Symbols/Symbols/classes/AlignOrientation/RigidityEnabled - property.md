---
title: AlignOrientation.RigidityEnabled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AlignOrientation/properties/AlignOrientation.RigidityEnabled
owner: AlignOrientation
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AlignOrientation.yaml
source_sha256: 747e15c75eaebece0f6807b983e50fac48d58e02867590bb6c17f9870d755981
member_sha256: 9e590f7d3d3163fdfe28af983dc1838665666d9f04971165c1163e54751eae06
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AlignOrientation.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AlignOrientation.RigidityEnabled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AlignOrientation.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#alignorientation) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
AlignOrientation.RigidityEnabled: boolean
```

Whether torque is dependent on other properties, or if the physics solver
reacts as quickly as possible to complete the alignment.

Whether torque is dependent on other properties, or if the physics solver
reacts as quickly as possible to complete the alignment. If `false`
(default), the torque is determined by
[MaxTorque](MaxTorque%20-%20property.md),
[MaxAngularVelocity](MaxAngularVelocity%20-%20property.md), and
[Responsiveness](Responsiveness%20-%20property.md). If `true`, the
physics solver reacts as quickly as possible to complete the alignment.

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
  "category": "AlignOrientation",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AlignOrientation.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AlignOrientation#RigidityEnabled) · [Exact member record](../../../Records/Members/f71dbfaa7058b451596e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
