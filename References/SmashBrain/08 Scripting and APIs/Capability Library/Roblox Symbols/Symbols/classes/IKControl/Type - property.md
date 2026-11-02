---
title: IKControl.Type — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/IKControl/properties/IKControl.Type
owner: IKControl
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/IKControl.yaml
source_sha256: 8f691362d0960b58e6c1b481a13d1f419ce602e40a6695236794a3d23e06a9ab
member_sha256: 74fed90f5a536b3c9ddf0a2b296ca85ff9e529540f1e597eb29d62b827886ee1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IKControl.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# IKControl.Type — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IKControl.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#ikcontrol) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
IKControl.Type: IKControlType
```

Specifies how the solver satisfies this control.

By changing the [Type](Type%20-%20property.md), you can change the behavior
of the control. These are the available options:

- Transform: it's a full 6-DoF constraint. Aligns the
  [EndEffector](EndEffector%20-%20property.md) [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) to that of
  the [Target](Target%20-%20property.md).
- Position: aligns the [EndEffector](EndEffector%20-%20property.md) position
  to that of the [Target](Target%20-%20property.md).
- Rotation: aligns the [EndEffector](EndEffector%20-%20property.md) rotation
  to that of the [Target](Target%20-%20property.md).
- LookAt: moves and orients the whole chain to make an axis (by default
  the forward axis) on the [EndEffector](EndEffector%20-%20property.md) point
  at a position in the world specified by [Target](Target%20-%20property.md).

**Type:** `IKControlType` — [IKControlType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/IKControlType.md)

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
  "category": "Behavior",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Animation"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IKControl.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/IKControl#Type) · [Exact member record](../../../Records/Members/d8995498cc96f7fc014f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
