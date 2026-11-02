---
title: SensorBase:Sense — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SensorBase/methods/SensorBase:Sense
owner: SensorBase
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SensorBase.yaml
source_sha256: 9d48bd8aaed40013f0e8343ad67ef2945efddafe23fd16df089e5a87da83460d
member_sha256: 751f4728a823de9f3270ac73ed1e1669b3cecb1ba1b0cb49e1f97d0d05552b5c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SensorBase.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SensorBase:Sense — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SensorBase.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#sensorbase) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SensorBase:Sense() -> ()
```

Recomputes the sensor's output properties immediately.

Recomputes the sensor's output properties immediately.

This method is deprecated and should not be used in new work. When
[UpdateType](UpdateType%20-%20property.md) is [SensorUpdateType.OnRead](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SensorUpdateType.md)
(the default), the sensor recalculates its output properties automatically
the next time you read them, so calling this method is unnecessary. When
[UpdateType](UpdateType%20-%20property.md) is
[SensorUpdateType.Manual](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SensorUpdateType.md), the outputs are never recomputed
automatically; set the output properties yourself rather than calling this
method.

### Deprecation notice

This method should not be used in new work.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SensorBase.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SensorBase#Sense) · [Exact member record](../../../Records/Members/9cbd70e37fd8f55765bc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
