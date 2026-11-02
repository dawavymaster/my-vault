---
title: AudioListener.AcousticSimulationEnabled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioListener/properties/AudioListener.AcousticSimulationEnabled
owner: AudioListener
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioListener.yaml
source_sha256: 32f3d8c20916c9f91c2487c3b677d95240282c59f7aeaa961c99fba0791ac538
member_sha256: f1567436159f1f92ac4179af29bdef1f384dd669d53b63e99ff04622265c90ea
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioListener.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioListener.AcousticSimulationEnabled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioListener.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiolistener) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioListener.AcousticSimulationEnabled: boolean
```

Determines whether acoustic simulation should be used for this
[AudioListener](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioListener.md).

Determines whether sound being heard by this [AudioListener](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioListener.md) shoud
automatically implement features of acoustic simulation, such as occlusion
(being muffled through walls), diffraction (bending around corners), and
reverberation (echoing off of walls), when being sourced from an
[AudioEmitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md). Note that the [AudioEmitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md) also
needs its
[AcousticSimulationEnabled](../AudioEmitter/AcousticSimulationEnabled%20-%20property.md)
property set to `true` for the effects to occur.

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
  "category": "Simulation",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioListener.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioListener#AcousticSimulationEnabled) · [Exact member record](../../../Records/Members/c598f62e49ae0429fee3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
