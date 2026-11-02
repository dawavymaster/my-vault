---
title: Sound.TimePosition — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Sound/properties/Sound.TimePosition
owner: Sound
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Sound.yaml
source_sha256: fe7c51430f13386bb6cdeffddfcc4f910748f5f90e22cf7a1c75f8ab96698112
member_sha256: 79637bb42b45a1fbd50d2aa97468c34e8ed61d8bdfcc172488b0d285294bb661
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sound.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Sound.TimePosition — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#sound) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Sound.TimePosition: double
```

Progress of the [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) in seconds. Can be changed to move the
playback position of the [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) both before and during playback.

This property reflects the progress of the [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) in seconds. It
can be changed to move the playback position of the sound both before and
during playback.

As a [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) is played, [TimePosition](TimePosition%20-%20property.md)
increases at a rate of [PlaybackSpeed](PlaybackSpeed%20-%20property.md) per
second. Once [TimePosition](TimePosition%20-%20property.md) reaches
[TimeLength](TimeLength%20-%20property.md), the sound will stop unless it is
[Looped](Looped%20-%20property.md).

Note that setting [TimePosition](TimePosition%20-%20property.md) to a value
greater than the length in a looped track will not cause it to wrap
around. If that behavior is desired, consider the following code snippet:

**Type:** `double`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Playback",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "LegacySound"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Sound-TimePosition",
  "Sound-TimePosition-2"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sound.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Sound#TimePosition) · [Exact member record](../../../Records/Members/2356e98359787d656ee3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
