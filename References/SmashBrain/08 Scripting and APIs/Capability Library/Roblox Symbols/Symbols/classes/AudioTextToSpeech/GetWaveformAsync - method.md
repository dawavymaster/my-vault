---
title: AudioTextToSpeech:GetWaveformAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioTextToSpeech/methods/AudioTextToSpeech:GetWaveformAsync
owner: AudioTextToSpeech
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioTextToSpeech.yaml
source_sha256: 60bcb0d9c3ec3fc048d96b47318d410a9b668e27ca4d8d601714c2c63b6bd4f4
member_sha256: 7aaaffa3ad856cde3e2357e762052b5f1cf6488c3901408e24d83caec465fa79
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioTextToSpeech.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioTextToSpeech:GetWaveformAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioTextToSpeech.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiotexttospeech) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioTextToSpeech:GetWaveformAsync(timeRange: NumberRange, samples: int) -> Array
```

Returns a sampling of the waveform data for the generated audio.

Returns a sampling of the waveform data for the generated text-to-speech
audio. This can be used to check the volume of the audio over the course
of its duration without playing it.

### Parameters

**timeRange** — `NumberRange` — [NumberRange](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberRange.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The start and end time (in seconds) of the segment to read.

**samples** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The number of samples to return for the specified range.

### Returns

**Result 1** — `Array`

A table of `samples` numbers ranging between -1 and 1 representing the
sampled waveform,

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioTextToSpeech.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioTextToSpeech#GetWaveformAsync) · [Exact member record](../../../Records/Members/9859d23b5eb51e7371fc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
