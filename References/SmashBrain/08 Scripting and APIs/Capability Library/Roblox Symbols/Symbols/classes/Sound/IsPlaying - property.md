---
title: Sound.IsPlaying — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Sound/properties/Sound.IsPlaying
owner: Sound
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Sound.yaml
source_sha256: fe7c51430f13386bb6cdeffddfcc4f910748f5f90e22cf7a1c75f8ab96698112
member_sha256: 67e9a1bbe993624d68b4f22b05f1eb520dcf9e9517d20b412b5b0e686e2fa7f7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sound.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Sound.IsPlaying — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#sound) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Sound.IsPlaying: boolean
```

Read-only property which returns `true` when the [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) is playing.

This read-only property returns true when the [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) is playing.

As [IsPlaying](IsPlaying%20-%20property.md) is read-only, it cannot be used to
play the sound; [Play()](Play%20-%20method.md) should be used instead.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sound.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Sound#IsPlaying) · [Exact member record](../../../Records/Members/66808e34c100703fa3f5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
