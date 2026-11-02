---
title: AudioPlayer.PlaybackRegion — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioPlayer/properties/AudioPlayer.PlaybackRegion
owner: AudioPlayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioPlayer.yaml
source_sha256: 7bc31f6fb728b48e6e12b02b7fb1937f497f37fb6ecb408cea723dc6d79c56dc
member_sha256: cd20215ef6148ea058c9ac5d1268866062fe3fc37572eb540e8895e24fe19dfb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioPlayer.PlaybackRegion — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioPlayer.PlaybackRegion: NumberRange
```

Range in seconds denoting a desired start time (minimum) and stop time
(maximum) within the [TimeLength](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md).

Range in seconds denoting a desired start time (minimum) and stop time
(maximum) within the [TimeLength](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md).

If the [PlaybackRegion](PlaybackRegion%20-%20property.md) minimum is
**greater** than 0, the sound begins playing from the
[PlaybackRegion](PlaybackRegion%20-%20property.md) minimum time.

If the [PlaybackRegion](PlaybackRegion%20-%20property.md) minimum is
**less** than 0, the sound begins playing from 0.

If the [PlaybackRegion](PlaybackRegion%20-%20property.md) maximum is
**greater** than the [TimeLength](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md), the sound
stops at [TimeLength](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md).

If the [PlaybackRegion](PlaybackRegion%20-%20property.md) maximum is
**less** than the [TimeLength](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md), the sound
stops at exactly the [PlaybackRegion](PlaybackRegion%20-%20property.md)
maximum.

If the [PlaybackRegion](PlaybackRegion%20-%20property.md) minimum
**equals** the [PlaybackRegion](PlaybackRegion%20-%20property.md) maximum,
the sound plays in its entirety.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer#PlaybackRegion) · [Exact member record](../../../Records/Members/408928523aec7bd4e5a4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
