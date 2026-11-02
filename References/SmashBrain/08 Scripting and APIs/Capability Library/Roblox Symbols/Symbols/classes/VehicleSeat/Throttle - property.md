---
title: VehicleSeat.Throttle — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VehicleSeat/properties/VehicleSeat.Throttle
owner: VehicleSeat
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VehicleSeat.yaml
source_sha256: 43ebe604d8a6e296a5522d144418aee2ae9722f4ed829ecb361d52691de58396
member_sha256: e10659071610e8120ddc274c6941f2db86d1d40394f0c93eecde4daf487af2d4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VehicleSeat.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VehicleSeat.Throttle — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VehicleSeat.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#vehicleseat) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md).

### Declaration

```text
VehicleSeat.Throttle: int
```

The direction of throttle, tied to forward and backward movement inputs.

The direction of throttle, tied to forward and backward movement inputs.
Can be either `1` (forward), `0` (null), or `-1` (reverse). Will refresh
back to `0` unless constantly set.

### Deprecation notice

This property is not longer replicated and has been deprecated in favor of
[ThrottleFloat](ThrottleFloat%20-%20property.md) which is a float variant
and should be used instead.

**Type:** `int`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Control",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic",
    "AvatarBehavior"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VehicleSeat.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat#Throttle) · [Exact member record](../../../Records/Members/6ae2a9a1310e65b629d0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
