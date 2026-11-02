---
title: GroundController.GroundOffset — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GroundController/properties/GroundController.GroundOffset
owner: GroundController
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GroundController.yaml
source_sha256: 826414fd66c305d6d0b98466d514f9ae14f5cfb887cb52780207ac643f82a27c
member_sha256: 3eff7eb93e84d551131269d8ecff1a78cb72f90a6b890d516590d46a1579b535
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroundController.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GroundController.GroundOffset — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GroundController.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#groundcontroller) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [ControllerBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerBase.md).

### Declaration

```text
GroundController.GroundOffset: float
```

The target distance above the ground to keep the
[ControllerManager.RootPart](../ControllerManager/RootPart%20-%20property.md) at.

The target distance above the
[ControllerManager.GroundSensor.HitPosition](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerManager.md) to keep the
[ControllerManager.RootPart](../ControllerManager/RootPart%20-%20property.md) at. If the root part is below this
offset from the ground, a force is applied to raise up to this height. If
it's above, nothing happens.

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
  "category": "Movement",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroundController.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GroundController#GroundOffset) · [Exact member record](../../../Records/Members/6546b20e7c6b8c4ce4fc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
