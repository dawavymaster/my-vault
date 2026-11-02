---
title: BodyAngularVelocity.maxTorque — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BodyAngularVelocity/properties/BodyAngularVelocity.maxTorque
owner: BodyAngularVelocity
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BodyAngularVelocity.yaml
source_sha256: dec5c9d75d2cdd88b9f2c21e911f6591de6d91ecbc759b6a9b51e25eab93f44a
member_sha256: 3b03dd22fad3e952ac8e9ff3a87c1ba44ce319c852908cda79fe6fdc1d26b7d3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyAngularVelocity.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BodyAngularVelocity.maxTorque — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BodyAngularVelocity.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#bodyangularvelocity) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Deprecated"]`.

**Owner deprecation notice:**

This object is deprecated and should not be used for new work. Use
[AngularVelocity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AngularVelocity.md) instead, and see the
[legacy conversion notes](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/physics/mover-constraints.md).

Owner declared inheritance: [BodyMover](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BodyMover.md).

### Declaration

```text
BodyAngularVelocity.maxTorque: Vector3
```

Determines how much force can be applied to each axis.

The maxTorque property is a deprecated variant of
[BodyAngularVelocity.MaxTorque](MaxTorque%20-%20property%20-%2060ec9f6a.md) that lets you set how much force
could be applied to each axis.

### Deprecation notice

This deprecated property is a variant of
[BodyAngularVelocity.MaxTorque](MaxTorque%20-%20property%20-%2060ec9f6a.md) which should be used instead.

**Type:** `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated",
    "Deprecated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Goals",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": [
    "Physics"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyAngularVelocity.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BodyAngularVelocity#maxTorque) · [Exact member record](../../../Records/Members/ba026362ff9069110ca5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
