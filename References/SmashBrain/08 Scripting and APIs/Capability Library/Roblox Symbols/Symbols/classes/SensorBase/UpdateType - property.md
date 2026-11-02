---
title: SensorBase.UpdateType — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SensorBase/properties/SensorBase.UpdateType
owner: SensorBase
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SensorBase.yaml
source_sha256: 9d48bd8aaed40013f0e8343ad67ef2945efddafe23fd16df089e5a87da83460d
member_sha256: a09554b470540f47c714224a271ddbb27f5c54a6a8492781508500acccdb9234
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SensorBase.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SensorBase.UpdateType — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SensorBase.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#sensorbase) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SensorBase.UpdateType: SensorUpdateType
```

Determines how the sensor will update its output data.

Determines how the sensor will update its output data.

With [SensorUpdateType.OnRead](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SensorUpdateType.md), internal sensor logic is run so that
the output properties are always up to date. In this mode, the sensor will
only run if you read the properties and they are currently outdated.

With [SensorUpdateType.Manual](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SensorUpdateType.md), the output properties will never
change. Instead, you can write your own scripts to set the output
properties as you like.

**Type:** `SensorUpdateType` — [SensorUpdateType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SensorUpdateType.md)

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
  "category": "Settings",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SensorBase.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SensorBase#UpdateType) · [Exact member record](../../../Records/Members/31582c86bc935a722e7d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
