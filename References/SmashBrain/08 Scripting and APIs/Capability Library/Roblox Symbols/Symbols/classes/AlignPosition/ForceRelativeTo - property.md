---
title: AlignPosition.ForceRelativeTo — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AlignPosition/properties/AlignPosition.ForceRelativeTo
owner: AlignPosition
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AlignPosition.yaml
source_sha256: 383d1b2073cb2b6d13cdc3678c33077c0c0f4335aa86e8b8c4818b7dd3242770
member_sha256: 35e57ffbd7de1d610ffb02b3b21b169901726354411df0a6e84fde6c7a4d8632
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AlignPosition.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AlignPosition.ForceRelativeTo — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AlignPosition.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#alignposition) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
AlignPosition.ForceRelativeTo: ActuatorRelativeTo
```

Determines the axes that the constraint uses to limit the force. Only
applies when [RigidityEnabled](RigidityEnabled%20-%20property.md) is
`false` and [AlignPosition.ForceLimitMode](ForceLimitMode%20-%20property.md) is
[PerAxis](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ForceLimitMode.md). .

Determines the axes that the constraint uses to limit the force. Only
applies when [RigidityEnabled](RigidityEnabled%20-%20property.md) is
`false` and [AlignPosition.ForceLimitMode](ForceLimitMode%20-%20property.md) is
[PerAxis](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ForceLimitMode.md). When set to
[World](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md), the constraint force is computed in the
world reference frame and the force limits specified in
[MaxAxesForce](MaxAxesForce%20-%20property.md) refer to the axes of the
world coordinate system. When set to [Attachment0](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md)
or [Attachment1](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md), the force limits specified in
[MaxAxesForce](MaxAxesForce%20-%20property.md) refer to the axes of the
specified attachment coordinate system.

**Type:** `ActuatorRelativeTo` — [ActuatorRelativeTo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md)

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
  "category": "Compliance",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AlignPosition.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AlignPosition#ForceRelativeTo) · [Exact member record](../../../Records/Members/ba1d56ef471c4f91dc3d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
