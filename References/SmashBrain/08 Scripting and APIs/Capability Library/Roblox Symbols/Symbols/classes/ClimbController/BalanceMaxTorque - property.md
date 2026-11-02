---
title: ClimbController.BalanceMaxTorque — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ClimbController/properties/ClimbController.BalanceMaxTorque
owner: ClimbController
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ClimbController.yaml
source_sha256: 967e6920ab25ddab6debd8b13f67dd831f00bfb88749ce706b8012317e432176
member_sha256: 54266bebe0656fc555640b9a41e202675c739ffe01a3c49796cbefee0f7543ef
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ClimbController.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ClimbController.BalanceMaxTorque — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ClimbController.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#climbcontroller) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [ControllerBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerBase.md).

### Declaration

```text
ClimbController.BalanceMaxTorque: float
```

The maximum torque used to keep the [ControllerManager.RootPart](../ControllerManager/RootPart%20-%20property.md)
aligned upright and aligned to the climbed surface.

The maximum torque used to keep the [ControllerManager.RootPart](../ControllerManager/RootPart%20-%20property.md)
aligned upright and aligned to the
[ControllerManager.ClimbSensor.HitNormal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerManager.md). When misaligned, this
amount of torque is applied to reach the
[BalanceSpeed](BalanceSpeed%20-%20property.md) and realign the root
part. A higher torque means more force is required to cause the root part
to tilt. This property is hidden and has no effect when
[ControllerBase.BalanceRigidityEnabled](../ControllerBase/BalanceRigidityEnabled%20-%20property.md) is true.

**Type:** `float`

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
  "category": "Balance",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ClimbController.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ClimbController#BalanceMaxTorque) · [Exact member record](../../../Records/Members/3441c214625aa1677475.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
