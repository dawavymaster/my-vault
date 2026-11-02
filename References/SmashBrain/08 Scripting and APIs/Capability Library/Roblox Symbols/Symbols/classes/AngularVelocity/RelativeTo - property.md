---
title: AngularVelocity.RelativeTo — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AngularVelocity/properties/AngularVelocity.RelativeTo
owner: AngularVelocity
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AngularVelocity.yaml
source_sha256: 54c241169111680c0d87dd5df2c401061eb669b926ef58ec9ae3275a81ff6f60
member_sha256: 60b443dcd5a0bb61153fc3cdd1daf8d3bdcc13734cc8090a5bb7529a905bfe4a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AngularVelocity.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AngularVelocity.RelativeTo — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AngularVelocity.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#angularvelocity) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
AngularVelocity.RelativeTo: ActuatorRelativeTo
```

The [ActuatorRelativeTo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md) value specifying the coordinate frame in
which the [AngularVelocity](AngularVelocity%20-%20property.md) vector
is expressed; defaults to [World](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md).

The coordinate frame in which the
[AngularVelocity](AngularVelocity%20-%20property.md) vector is
expressed, selected by an [ActuatorRelativeTo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md) value. If set to
[World](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md), the angular velocity vector is used as
is. If set to [Attachment1](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md), the angular velocity
is transformed by the [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) of the assigned attachment.

[RelativeTo](RelativeTo%20-%20property.md) can also be set to
[Attachment0](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md), but it makes no physical sense and
will lead to unpredictable behaviors.

**Type:** `ActuatorRelativeTo` — [ActuatorRelativeTo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ActuatorRelativeTo.md)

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
  "category": "Torque",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AngularVelocity.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AngularVelocity#RelativeTo) · [Exact member record](../../../Records/Members/6eb1302cdf89d8f69686.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
