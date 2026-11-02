---
title: RocketPropulsion.ThrustP — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RocketPropulsion/properties/RocketPropulsion.ThrustP
owner: RocketPropulsion
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RocketPropulsion.yaml
source_sha256: b7fd741d8c22cda5ac712b8b2a2c8cd87bc26a7935f7a34b3e29142319e7aa36
member_sha256: 76e68793313b381c4fcd48fd8a986ca4653bc9509713a2958a4315097c03e702
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RocketPropulsion.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RocketPropulsion.ThrustP — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RocketPropulsion.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#rocketpropulsion) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Deprecated"]`.

**Owner deprecation notice:**

This object is deprecated and should not be used for new work. Use
[LineForce](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LineForce.md) instead, and see the
[legacy conversion notes](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/physics/mover-constraints.md).

Owner declared inheritance: [BodyMover](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BodyMover.md).

### Declaration

```text
RocketPropulsion.ThrustP: float
```

Determines how aggressive of a force is applied in reaching the
[Target](Target%20-%20property.md).

This property determines how much power is used while applying force in
order to reach the [Target](Target%20-%20property.md) position. The
higher this value, the more power will be used and the faster it will be
used. This property works similarly to [BodyPosition.P](../BodyPosition/P%20-%20property.md).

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
  "category": "Thrust",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Physics"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RocketPropulsion.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RocketPropulsion#ThrustP) · [Exact member record](../../../Records/Members/32c4517ea3f73a41ff9f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
