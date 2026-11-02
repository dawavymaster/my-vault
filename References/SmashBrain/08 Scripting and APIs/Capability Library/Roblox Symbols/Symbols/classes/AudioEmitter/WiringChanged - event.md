---
title: AudioEmitter.WiringChanged — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioEmitter/events/AudioEmitter.WiringChanged
owner: AudioEmitter
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioEmitter.yaml
source_sha256: 2acb50f8c17352436b2da58488ef4652200904c6df4dee68d3e01a2494e4db5c
member_sha256: 177c29b3810e3321e1b34fe6e2b5fb1c9432d857b0949390ed2636b10c96d6be
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEmitter.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioEmitter.WiringChanged — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioemitter) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioEmitter.WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)
```

Fires when another instance is connected to or disconnected from the
[AudioEmitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md) via a [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md).

Event that fires after a [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) becomes connected or disconnected,
and that [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) is now or was previously connected to a pin on the
[AudioEmitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md) and to some other wirable instance.

### Parameters

**connected** — `boolean`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Whether the instance got connected or disconnected.

**pin** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The pin on the [AudioEmitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md) that the [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) targets.

**wire** — `Wire` — [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) between the [AudioEmitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md) and the other
instance.

**instance** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The other instance that is or was connected through the [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEmitter.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioEmitter#WiringChanged) · [Exact member record](../../../Records/Members/ce2bcd7059e6e00892e4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
