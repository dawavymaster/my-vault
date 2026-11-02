---
title: Sound.PlaybackRegion — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Sound/properties/Sound.PlaybackRegion
owner: Sound
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Sound.yaml
source_sha256: fe7c51430f13386bb6cdeffddfcc4f910748f5f90e22cf7a1c75f8ab96698112
member_sha256: 4ed5fba40a0cc5324e457a73c219cc8ba1364e92546bebcf905af758d6e933e0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sound.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Sound.PlaybackRegion — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#sound) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Sound.PlaybackRegion: NumberRange
```

A range denoting a desired start and stop time within the
[TimeLength](TimeLength%20-%20property.md), in seconds.

A range denoting a desired start and stop time within the
[TimeLength](TimeLength%20-%20property.md), in seconds.

- If [PlaybackRegion.Min](PlaybackRegion%20-%20property.md) `>` `0`, the sound
  begins to play from the [PlaybackRegion.Min](PlaybackRegion%20-%20property.md)
  time.

- If [PlaybackRegion.Min](PlaybackRegion%20-%20property.md) `<` `0`, the sound
  begins to play from `0`.

- If [PlaybackRegion.Max](PlaybackRegion%20-%20property.md) `>`
  [Sound.TimeLength](TimeLength%20-%20property.md), the sound stops at [Sound.TimeLength](TimeLength%20-%20property.md).

- If [PlaybackRegion.Max](PlaybackRegion%20-%20property.md) `<`
  [Sound.TimeLength](TimeLength%20-%20property.md), the sound stops at **exactly** that time.

- If [PlaybackRegion.Min](PlaybackRegion%20-%20property.md) `==`
  [PlaybackRegion.Max](PlaybackRegion%20-%20property.md), this property is
  inactive.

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
    "LegacySound"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sound.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Sound#PlaybackRegion) · [Exact member record](../../../Records/Members/bed4e37eb7d32f7edb4d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
