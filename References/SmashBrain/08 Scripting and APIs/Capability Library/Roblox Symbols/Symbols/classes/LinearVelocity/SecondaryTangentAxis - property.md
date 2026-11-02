---
title: LinearVelocity.SecondaryTangentAxis — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LinearVelocity/properties/LinearVelocity.SecondaryTangentAxis
owner: LinearVelocity
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LinearVelocity.yaml
source_sha256: 29886288cf5ba8f66027e5a783675e0c0e8e7b5a4f83cea57589fabbf3f647ab
member_sha256: 06a20c13672af92c09ae536391fb974dac9d9242b477afcecccbd4a50a01f498
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LinearVelocity.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LinearVelocity.SecondaryTangentAxis — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LinearVelocity.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#linearvelocity) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
LinearVelocity.SecondaryTangentAxis: Vector3
```

The secondary axis in the plane, when
[VelocityConstraintMode](VelocityConstraintMode%20-%20property.md) is
set to [Plane](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/VelocityConstraintMode.md).

The secondary axis in the plane, when
[VelocityConstraintMode](VelocityConstraintMode%20-%20property.md) is
set to [Plane](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/VelocityConstraintMode.md). Value depends on the value of
[RelativeTo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LinearVelocity.md) as follows:

- If [RelativeTo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LinearVelocity.md) is set to
  [Attachment0](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md), this axis is the
  [SecondaryAxis](../Attachment/SecondaryAxis%20-%20property.md) of
  [Attachment0](../Constraint/Attachment0%20-%20property.md).
- If [RelativeTo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LinearVelocity.md) is set to
  [Attachment1](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md), this axis is the
  [SecondaryAxis](../Attachment/SecondaryAxis%20-%20property.md) of
  [Attachment1](../Constraint/Attachment1%20-%20property.md).
- If [RelativeTo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LinearVelocity.md) is set to
  [World](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md), this value must be specified in the
  world space.

**Type:** `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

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
  "category": "Plane",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Physics"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LinearVelocity.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LinearVelocity#SecondaryTangentAxis) · [Exact member record](../../../Records/Members/5a2c8d8f8597d6304294.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
