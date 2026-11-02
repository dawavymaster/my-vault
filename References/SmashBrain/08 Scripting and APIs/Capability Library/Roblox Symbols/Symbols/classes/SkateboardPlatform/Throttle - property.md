---
title: SkateboardPlatform.Throttle — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SkateboardPlatform/properties/SkateboardPlatform.Throttle
owner: SkateboardPlatform
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SkateboardPlatform.yaml
source_sha256: 20f39a459a4f73063feff0e43aa40616896c45bf5cec2f06143a240f9d5f652a
member_sha256: 266e0e7d476acf71b7cd892d8f65bc4239bfc8ed664584f1f9fb948936006f4b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SkateboardPlatform.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SkateboardPlatform.Throttle — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SkateboardPlatform.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#skateboardplatform) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Deprecated"]`.

**Owner deprecation notice:**

The SkateboardPlatform object has been deprecated and is no longer supported
by Roblox. Developers looking to create skateboards or similar vehicles are
advised to program their own systems. Additionally, the [VehicleSeat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VehicleSeat.md)
object can be used to quickly create simple vehicles.

Owner declared inheritance: [Part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md).

### Declaration

```text
SkateboardPlatform.Throttle: int
```

The direction of movement, tied to the keys W and S. Must be an integer 1
(forward), 0 (null), or -1 (reverse). Will refresh back to 0 unless
constantly set.

### Deprecation notice

The SkateboardPlatform object has been deprecated and is no longer
supported by Roblox. Developers looking to create skateboards or similar
vehicles are advised to program their own systems. Additionally, the
[VehicleSeat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VehicleSeat.md) object can be used to quickly create simple vehicles.

**Type:** `int`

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
  "category": "Control",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SkateboardPlatform.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SkateboardPlatform#Throttle) · [Exact member record](../../../Records/Members/c573fcee89dffc67182f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
