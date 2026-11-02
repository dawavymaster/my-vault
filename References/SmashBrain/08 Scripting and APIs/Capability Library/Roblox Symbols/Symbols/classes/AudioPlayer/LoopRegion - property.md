---
title: AudioPlayer.LoopRegion — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioPlayer/properties/AudioPlayer.LoopRegion
owner: AudioPlayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioPlayer.yaml
source_sha256: 7bc31f6fb728b48e6e12b02b7fb1937f497f37fb6ecb408cea723dc6d79c56dc
member_sha256: 9db799fe95aa32fd0f3951daaae185e139c9977306b034f51d7098174b05ec3e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioPlayer.LoopRegion — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioPlayer.LoopRegion: NumberRange
```

A range, in seconds, denoting a desired loop start and loop end within the
[PlaybackRegion](PlaybackRegion%20-%20property.md) of this
[AudioPlayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md).

A range, in seconds, denoting a desired loop start and loop end within the
[PlaybackRegion](PlaybackRegion%20-%20property.md) of this
[AudioPlayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md).

If the [LoopRegion](LoopRegion%20-%20property.md) minimum is **greater**
than the [PlaybackRegion](PlaybackRegion%20-%20property.md) minimum, the
loop starts from the [LoopRegion](LoopRegion%20-%20property.md) minimum.

If the [LoopRegion](LoopRegion%20-%20property.md) minimum is **less** than
the [PlaybackRegion](PlaybackRegion%20-%20property.md) minimum, the loop
starts from the [PlaybackRegion](PlaybackRegion%20-%20property.md) minimum.

If the [LoopRegion](LoopRegion%20-%20property.md) maximum is **greater**
than the [PlaybackRegion](PlaybackRegion%20-%20property.md) maximum, the
loop ends at the [PlaybackRegion](PlaybackRegion%20-%20property.md)
maximum.

If the [LoopRegion](LoopRegion%20-%20property.md) maximum is **less** than
the [PlaybackRegion](PlaybackRegion%20-%20property.md) maximum, the loop
ends at exactly the [LoopRegion](LoopRegion%20-%20property.md) maximum.

If the [LoopRegion](LoopRegion%20-%20property.md) minimum **equals** the
[LoopRegion](LoopRegion%20-%20property.md) maximum, the [AudioPlayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md)
uses the [PlaybackRegion](PlaybackRegion%20-%20property.md) property
instead.

**Type:** `NumberRange` — [NumberRange](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberRange.md)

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
  "category": "Regions",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer#LoopRegion) · [Exact member record](../../../Records/Members/f43feac4036fb985fbb6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
