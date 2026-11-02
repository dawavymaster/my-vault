---
title: SoundService.RolloffScale — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SoundService/properties/SoundService.RolloffScale
owner: SoundService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SoundService.yaml
source_sha256: 74139a1816b5901b0b2482b67e809a08c60563e474d579a6a4c6116f1d586355
member_sha256: 3d71ddd942ab766375d08fd8792024de649eb5e0e873de57f744330a623bcc91
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SoundService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SoundService.RolloffScale — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#soundservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SoundService.RolloffScale: float
```

Determines how fast the volume of a [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) attenuates beyond its
[Sound.RollOffMinDistance](../Sound/RollOffMinDistance%20-%20property.md).

Determines how fast the volume of a spatialized [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) attenuates.
This impacts any [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) parented to a [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) or
[Attachment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md).

A higher [RolloffScale](RolloffScale%20-%20property.md) means the volume
of a [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) will attenuate more rapidly as the distance between the
listener and the [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) grows. More precisely, the volume of
the [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) will still start attenuating at a distance equal to
[Sound.RollOffMinDistance](../Sound/RollOffMinDistance%20-%20property.md), but the attenuation curve will be
steeper or more gradual based on the value of
[RolloffScale](RolloffScale%20-%20property.md). Note that the
[Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) will still be inaudible past its the
[Sound.RollOffMaxDistance](../Sound/RollOffMaxDistance%20-%20property.md) regardless of the value of
[SoundService.RolloffScale](RolloffScale%20-%20property.md).

Note that this property does not affect the behavior of instances in the
advanced audio system, such as [AudioEmitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md). See
[AudioEmitter:SetDistanceAttenuation](../AudioEmitter/SetDistanceAttenuation%20-%20method.md) for a way to apply custom
attenuation in that system.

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
  "category": "Data",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SoundService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SoundService#RolloffScale) · [Exact member record](../../../Records/Members/bf785fb18385a6076e29.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
