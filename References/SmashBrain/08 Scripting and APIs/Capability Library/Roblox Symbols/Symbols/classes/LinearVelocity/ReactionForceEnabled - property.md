---
title: LinearVelocity.ReactionForceEnabled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LinearVelocity/properties/LinearVelocity.ReactionForceEnabled
owner: LinearVelocity
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LinearVelocity.yaml
source_sha256: 29886288cf5ba8f66027e5a783675e0c0e8e7b5a4f83cea57589fabbf3f647ab
member_sha256: 7e05206189bd1a79561536df839dd6477596885b4d05df4dcbe5d62a1a726b4a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LinearVelocity.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LinearVelocity.ReactionForceEnabled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LinearVelocity.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#linearvelocity) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
LinearVelocity.ReactionForceEnabled: boolean
```

Determines whether an equal and opposite reaction force is also applied to
the assembly of [Attachment1](../Constraint/Attachment1%20-%20property.md) when
[RelativeTo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LinearVelocity.md) is
[Attachment1](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md).

Determines whether the constraint applies an equal and opposite reaction
force to the assembly of [Attachment1](../Constraint/Attachment1%20-%20property.md).
Defaults to `true`. This reaction force is relevant when
[RelativeTo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LinearVelocity.md) is
[ActuatorRelativeTo.Attachment1](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md) — the mode in which the constraint
drives the `Attachment0` assembly's velocity relative to the `Attachment1`
assembly. Because `RelativeTo` defaults to
[ActuatorRelativeTo.World](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md), this property is typically only
meaningful once `RelativeTo` is set to `Attachment1`.

When enabled in that mode, the constraint applies the reaction force to
the `Attachment1` assembly, coupling the two assemblies. When disabled,
the constraint applies force only to the `Attachment0` assembly; the
`Attachment1` assembly receives no reaction force, though its pose and
velocity are still read as the reference frame for the target velocity.

**Type:** `boolean`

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
  "category": "Mode",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LinearVelocity.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LinearVelocity#ReactionForceEnabled) · [Exact member record](../../../Records/Members/01d5ee85e98b1662478d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
