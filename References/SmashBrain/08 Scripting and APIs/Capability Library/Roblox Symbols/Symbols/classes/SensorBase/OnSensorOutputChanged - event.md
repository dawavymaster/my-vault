---
title: SensorBase.OnSensorOutputChanged — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SensorBase/events/SensorBase.OnSensorOutputChanged
owner: SensorBase
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SensorBase.yaml
source_sha256: 9d48bd8aaed40013f0e8343ad67ef2945efddafe23fd16df089e5a87da83460d
member_sha256: 2f580080129e17b8d24f8ae2f66d15e6e48f5945b9516291df2fa81b0d31e54e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SensorBase.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SensorBase.OnSensorOutputChanged — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SensorBase.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#sensorbase) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SensorBase.OnSensorOutputChanged()
```

Fires when one of the sensor's output properties changes value.

Fires when one of the sensor's output properties changes value. The event
carries no arguments; read the relevant output property to get its new
value.

A sensor only recomputes its outputs while
[UpdateType](UpdateType%20-%20property.md) is [SensorUpdateType.OnRead](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SensorUpdateType.md)
(the default), so with the default update type this event fires as the
outputs are recalculated on read. When
[UpdateType](UpdateType%20-%20property.md) is
[SensorUpdateType.Manual](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SensorUpdateType.md), the outputs — and therefore this event —
change only when you set the output properties yourself.

### Parameters

The upstream declaration lists no parameters.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SensorBase.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SensorBase#OnSensorOutputChanged) · [Exact member record](../../../Records/Members/4d67c0be429a880c19f3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
