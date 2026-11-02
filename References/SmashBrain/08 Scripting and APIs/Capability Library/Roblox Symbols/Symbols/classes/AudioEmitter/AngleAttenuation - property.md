---
title: AudioEmitter.AngleAttenuation — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioEmitter/properties/AudioEmitter.AngleAttenuation
owner: AudioEmitter
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioEmitter.yaml
source_sha256: 2acb50f8c17352436b2da58488ef4652200904c6df4dee68d3e01a2494e4db5c
member_sha256: d8dd0fbfa0979306ac2bed1939cd8669338572d1829f4b03c543ac973e10df0a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEmitter.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioEmitter.AngleAttenuation — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioemitter) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioEmitter.AngleAttenuation: BinaryString
```

Represents how the perceived volume of the emitted sound changes based on
the angle between a [AudioListener](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioListener.md) and the
[LookVector](../../datatypes/CFrame/LookVector%20-%20property.md) associated with the
[AudioEmitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md).

Represents a volume-over-angle curve that affects how loudly a
[AudioListener](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioListener.md) will hear the [AudioEmitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md), based on the
angle between them and the [LookVector](../../datatypes/CFrame/LookVector%20-%20property.md)
associated with the [AudioEmitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md).

This property is internal and can't be accessed by scripts; it exists to
support replication. See
[SetAngleAttenuation()](SetAngleAttenuation%20-%20method.md) for usage
details.

**Type:** `BinaryString`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "RobloxEngineSecurity",
    "write": "RobloxEngineSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Emission",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEmitter.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioEmitter#AngleAttenuation) · [Exact member record](../../../Records/Members/0a30740dbdf0a51cabef.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
