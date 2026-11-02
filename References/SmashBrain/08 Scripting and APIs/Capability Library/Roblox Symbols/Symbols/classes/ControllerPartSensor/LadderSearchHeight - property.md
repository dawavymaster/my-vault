---
title: ControllerPartSensor.LadderSearchHeight — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ControllerPartSensor/properties/ControllerPartSensor.LadderSearchHeight
owner: ControllerPartSensor
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ControllerPartSensor.yaml
source_sha256: 6cd9328aaac73e301c78cd4a08c9fe26bc4269b3e6ac50f556c32937205b05d0
member_sha256: b6d69bb57aa0033ef0ae7caa915664d0cd5684e9af2827c5437e1a7bd4e82bfb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerPartSensor.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ControllerPartSensor.LadderSearchHeight — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerPartSensor.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#controllerpartsensor) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [ControllerSensor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerSensor.md).

### Declaration

```text
ControllerPartSensor.LadderSearchHeight: float
```

The upper bound, in studs, of the vertical region the sensor searches for
a ladder when [ControllerPartSensor.SensorMode](SensorMode%20-%20property.md) is set to a ladder
mode.

Top of the vertical extent the sensor scans for a climbable ladder, in
studs relative to the sensor's parent [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md). Together with
[ControllerPartSensor.LadderSearchOffset](LadderSearchOffset%20-%20property.md), it defines the height
range: the region extends upward to `LadderSearchHeight` minus
`LadderSearchOffset`.

Defaults to `6`; clamped to non-negative values.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerPartSensor.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ControllerPartSensor#LadderSearchHeight) · [Exact member record](../../../Records/Members/0978988e3c87a0d5899a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
