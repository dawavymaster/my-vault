---
title: HingeConstraint.ServoMaxTorque — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HingeConstraint/properties/HingeConstraint.ServoMaxTorque
owner: HingeConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HingeConstraint.yaml
source_sha256: 1609f94884e9c4468e3cf05911fb215369158ef998725d4057d6c285865a1251
member_sha256: 3ff5e536a4578ea2b4a96417091b0d76aea491cc4a575bc6b20e3fbbc7ac9a2a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HingeConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HingeConstraint.ServoMaxTorque — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HingeConstraint.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#hingeconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
HingeConstraint.ServoMaxTorque: float
```

The maximum torque a [HingeConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HingeConstraint.md) with
[ActuatorType](ActuatorType%20-%20property.md) set to
[Servo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorType.md) can apply when trying to reach its desired
[TargetAngle](TargetAngle%20-%20property.md).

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
  "category": "Servo",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HingeConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HingeConstraint#ServoMaxTorque) · [Exact member record](../../../Records/Members/ecdd21b4a39a9d0908b7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
