---
title: ClimbController.BalanceSpeed — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ClimbController/properties/ClimbController.BalanceSpeed
owner: ClimbController
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ClimbController.yaml
source_sha256: 967e6920ab25ddab6debd8b13f67dd831f00bfb88749ce706b8012317e432176
member_sha256: f45b0c43efac5dc624e39f8eacb35680eae6ac843171531eb7f3c8089159b373
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ClimbController.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ClimbController.BalanceSpeed — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ClimbController.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#climbcontroller) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [ControllerBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerBase.md).

### Declaration

```text
ClimbController.BalanceSpeed: float
```

The maximum angular speed used to align the
[ControllerManager.RootPart](../ControllerManager/RootPart%20-%20property.md) upright and with the climbed surface.

The maximum angular speed used to align the
[ControllerManager.RootPart](../ControllerManager/RootPart%20-%20property.md) upright and aligned to the
[ControllerManager.ClimbSensor.HitNormal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerManager.md). A lower value means it
takes longer for the root part to recover to the align position when
misaligned. A higher value results in a quicker recovery.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ClimbController.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ClimbController#BalanceSpeed) · [Exact member record](../../../Records/Members/7f47c188b0f3c77895e9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
