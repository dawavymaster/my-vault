---
title: AirController.BalanceMaxTorque — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AirController/properties/AirController.BalanceMaxTorque
owner: AirController
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AirController.yaml
source_sha256: 05f6807e6928df29255c0e1bf52ddde9872f4e13a172e5cb6378eda61c3d116a
member_sha256: 3bed08ebd7d0deefbc30689324a3a93ca6749e60b3077bde8beff26544143a7d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AirController.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AirController.BalanceMaxTorque — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AirController.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#aircontroller) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [ControllerBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerBase.md).

### Declaration

```text
AirController.BalanceMaxTorque: float
```

The maximum torque the character can use to remain balanced upright.

The maximum torque the character can use to remain balanced upright. When
misaligned, this amount of torque is applied to reach the
[BalanceSpeed](BalanceSpeed%20-%20property.md) and realign the character.
A higher torque means more force is required to cause the character to
tilt. A lower torque means it's easer for the character to flip in the
air. This property is hidden and has no effect when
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AirController.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AirController#BalanceMaxTorque) · [Exact member record](../../../Records/Members/dcb39097d25fc5f09cb0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
