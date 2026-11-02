---
title: ControllerPartSensor.SensedMaterial — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ControllerPartSensor/properties/ControllerPartSensor.SensedMaterial
owner: ControllerPartSensor
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ControllerPartSensor.yaml
source_sha256: 6cd9328aaac73e301c78cd4a08c9fe26bc4269b3e6ac50f556c32937205b05d0
member_sha256: 89d033c7ec866461c600662cd6cf7aaf5445f748054ea9689d57585962849ae1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerPartSensor.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ControllerPartSensor.SensedMaterial — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerPartSensor.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#controllerpartsensor) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [ControllerSensor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerSensor.md).

### Declaration

```text
ControllerPartSensor.SensedMaterial: Material
```

The surface [Material](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md) of the [ControllerPartSensor.SensedPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerPartSensor.md)
that the sensor is currently detecting.

Surface [Material](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md) of the part the sensor currently detects, matching
the material [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) floor and ladder detection report for the
same contact. Updated as an output alongside
[ControllerPartSensor.SensedPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerPartSensor.md),
[ControllerPartSensor.HitFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerPartSensor.md), and
[ControllerPartSensor.HitNormal](HitNormal%20-%20property.md) each time the sensor senses.

Defaults to [Material.Air](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md).

**Type:** `Material` — [Material](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md)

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
  "category": "Data",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerPartSensor.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ControllerPartSensor#SensedMaterial) · [Exact member record](../../../Records/Members/329d337064fd2f78e483.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
