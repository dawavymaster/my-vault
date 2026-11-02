---
title: Sound.IsPaused — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Sound/properties/Sound.IsPaused
owner: Sound
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Sound.yaml
source_sha256: fe7c51430f13386bb6cdeffddfcc4f910748f5f90e22cf7a1c75f8ab96698112
member_sha256: e4c6f78b58c04dafa2a01cc2f25eae44f1335cf6961fd9d3e2a49dc92a1b96f6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sound.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Sound.IsPaused — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#sound) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Sound.IsPaused: boolean
```

Read-only property which returns `true` when the [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) is not
playing.

This read-only property returns `true` when the [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) is not
playing. Note that it can return `true` if a sound has been paused using
[Pause()](Pause%20-%20method.md), if it has been stopped using
[Stop()](Stop%20-%20method.md), or the sound has never been played.

As [IsPaused](IsPaused%20-%20property.md) is read-only, it cannot be used to stop
the sound; [Stop()](Stop%20-%20method.md) or [Pause()](Pause%20-%20method.md)
should be used instead.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Hidden",
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Playback",
  "serialization": {
    "can_load": false,
    "can_save": false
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
  "Sound-IsPlaying-IsPaused"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sound.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Sound#IsPaused) · [Exact member record](../../../Records/Members/3248390f88581febd102.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
