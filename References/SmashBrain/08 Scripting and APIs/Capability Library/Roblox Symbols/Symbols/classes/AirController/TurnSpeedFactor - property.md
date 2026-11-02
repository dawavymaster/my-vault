---
title: AirController.TurnSpeedFactor — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AirController/properties/AirController.TurnSpeedFactor
owner: AirController
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AirController.yaml
source_sha256: 05f6807e6928df29255c0e1bf52ddde9872f4e13a172e5cb6378eda61c3d116a
member_sha256: b04e218d3e0434b6b26e37d1697ae5ecfd94d6b563ba10552d47f8d219359503
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AirController.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AirController.TurnSpeedFactor — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AirController.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#aircontroller) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [ControllerBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerBase.md).

### Declaration

```text
AirController.TurnSpeedFactor: float
```

The value multiplied by the [ControllerManager.BaseTurnSpeed](../ControllerManager/BaseTurnSpeed%20-%20property.md).

The value multiplied by the [ControllerManager.BaseTurnSpeed](../ControllerManager/BaseTurnSpeed%20-%20property.md) to
determine the final target angular velocity while this controller is
active. The angular velocity is applied when turning towards the
[ControllerManager.FacingDirection](../ControllerManager/FacingDirection%20-%20property.md).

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
  "category": "Turn",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AirController.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AirController#TurnSpeedFactor) · [Exact member record](../../../Records/Members/7771f58370ec4f1fefdf.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
