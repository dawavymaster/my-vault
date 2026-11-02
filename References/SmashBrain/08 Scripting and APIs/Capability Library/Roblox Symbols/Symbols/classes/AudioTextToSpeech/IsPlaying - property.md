---
title: AudioTextToSpeech.IsPlaying — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioTextToSpeech/properties/AudioTextToSpeech.IsPlaying
owner: AudioTextToSpeech
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioTextToSpeech.yaml
source_sha256: 60bcb0d9c3ec3fc048d96b47318d410a9b668e27ca4d8d601714c2c63b6bd4f4
member_sha256: afa49a456e68c12e40ff335086976b649ebd1704b1f8846cebc271c2bd9cfd66
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioTextToSpeech.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioTextToSpeech.IsPlaying — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioTextToSpeech.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiotexttospeech) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioTextToSpeech.IsPlaying: boolean
```

Denotes whether the [AudioTextToSpeech](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioTextToSpeech.md) object is currently playing.

Denotes whether the [AudioTextToSpeech](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioTextToSpeech.md) object is currently playing.
This property is read-only, but replicates. To play and stop an
[AudioTextToSpeech](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioTextToSpeech.md) object at runtime, use the
[Play()](Play%20-%20method.md) and
[Pause()](Pause%20-%20method.md) methods.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "RobloxEngineSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Playback",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioTextToSpeech.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioTextToSpeech#IsPlaying) · [Exact member record](../../../Records/Members/c60c8c7fd2074027705b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
