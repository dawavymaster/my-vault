---
title: AudioTextToSpeech.AutoLocalize — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioTextToSpeech/properties/AudioTextToSpeech.AutoLocalize
owner: AudioTextToSpeech
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioTextToSpeech.yaml
source_sha256: 60bcb0d9c3ec3fc048d96b47318d410a9b668e27ca4d8d601714c2c63b6bd4f4
member_sha256: 660509bd852d2c3c8c573ac09ecc2dd18e10a9ef77214b67934ced77c807e3e9
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioTextToSpeech.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioTextToSpeech.AutoLocalize — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioTextToSpeech.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiotexttospeech) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioTextToSpeech.AutoLocalize: boolean
```

Controls whether [AudioTextToSpeech.Text](Text%20-%20property.md) is automatically
translated into the player's language and routed to an appropriate voice.

When set to `true`, [AudioTextToSpeech.Text](Text%20-%20property.md) is automatically
translated into the player's language and routed to the most appropriate
[AudioTextToSpeech.VoiceId](VoiceId%20-%20property.md). For example, if a female voice ID is
used in English, Roblox routes to a female voice for other languages.

Text-to-speech currently supports automatic translation between the
following languages:

- Arabic
- Chinese (Mandarin)
- English
- French
- German
- Hindi
- Italian
- Japanese
- Korean
- Portuguese
- Spanish

Defaults to `true`.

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
  "category": "Asset",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioTextToSpeech.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioTextToSpeech#AutoLocalize) · [Exact member record](../../../Records/Members/d528cfef1056505190ad.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
