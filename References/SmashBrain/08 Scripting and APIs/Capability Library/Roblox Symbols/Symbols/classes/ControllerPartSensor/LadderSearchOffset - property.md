---
title: ControllerPartSensor.LadderSearchOffset — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ControllerPartSensor/properties/ControllerPartSensor.LadderSearchOffset
owner: ControllerPartSensor
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ControllerPartSensor.yaml
source_sha256: 6cd9328aaac73e301c78cd4a08c9fe26bc4269b3e6ac50f556c32937205b05d0
member_sha256: 55dd819d0f3946c7b95f383aeaf9f00bf3bac8a665bb40452a1edefe46a3784e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerPartSensor.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ControllerPartSensor.LadderSearchOffset — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerPartSensor.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#controllerpartsensor) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [ControllerSensor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerSensor.md).

### Declaration

```text
ControllerPartSensor.LadderSearchOffset: float
```

The downward offset, in studs, that positions the vertical region the
sensor searches for a ladder when [ControllerPartSensor.SensorMode](SensorMode%20-%20property.md)
is set to a ladder mode.

Downward offset, in studs relative to the parent [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md), that
positions the vertical extent scanned for a climbable ladder. Behaves like
a hip-height offset: increasing it lowers both the bottom and top of the
searched region, and scales the rung-spacing tolerance used to decide
whether a surface is climbable.

Defaults to `5`; clamped to non-negative values.

Only affects sensing when [ControllerPartSensor.SensorMode](SensorMode%20-%20property.md) is a
ladder mode such as [SensorMode.Ladder](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SensorMode.md). Because `SensorMode`
defaults to [SensorMode.Floor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SensorMode.md), this has no effect until `SensorMode`
is changed.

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
  "category": "Input",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerPartSensor.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ControllerPartSensor#LadderSearchOffset) · [Exact member record](../../../Records/Members/855a56804fe1bc50b032.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
