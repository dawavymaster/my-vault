---
title: ControllerManager.GroundSensor — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ControllerManager/properties/ControllerManager.GroundSensor
owner: ControllerManager
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ControllerManager.yaml
source_sha256: a06745f9a5852442463bbeaefa44e84694c332b7c2b7b3d108553b62e184d199
member_sha256: 4c257f7d3cc582607316161873674ad69b1c441599b98cc2e7b48552cbed3a5b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerManager.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ControllerManager.GroundSensor — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerManager.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#controllermanager) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ControllerManager.GroundSensor: ControllerSensor
```

A reference to the sensor data used while a [GroundController](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GroundController.md) is
active.

A reference to the sensor data used while a [GroundController](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GroundController.md) is
active. A [GroundController](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GroundController.md) will use the
[ControllerPartSensor.HitPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerPartSensor.md),
[ControllerPartSensor.HitFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerPartSensor.md), and
[ControllerPartSensor.HitNormal](../ControllerPartSensor/HitNormal%20-%20property.md) for ground movement computations.
Typically a [ControllerPartSensor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerPartSensor.md) set to [SensorMode.Floor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SensorMode.md) is
used here. Otherwise, you can override the sensor's outputs to direct what
sensor data you want the [GroundController](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GroundController.md) to use.

**Type:** `ControllerSensor` — [ControllerSensor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerSensor.md)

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
    "AvatarBehavior"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerManager.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ControllerManager#GroundSensor) · [Exact member record](../../../Records/Members/1d4406e9ac8e2eb9471f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
