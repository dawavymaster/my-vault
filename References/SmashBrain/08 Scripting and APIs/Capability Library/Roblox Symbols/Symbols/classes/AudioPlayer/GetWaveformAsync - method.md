---
title: AudioPlayer:GetWaveformAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioPlayer/methods/AudioPlayer:GetWaveformAsync
owner: AudioPlayer
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioPlayer.yaml
source_sha256: 7bc31f6fb728b48e6e12b02b7fb1937f497f37fb6ecb408cea723dc6d79c56dc
member_sha256: cb34bb8279c39438a4f81573ad1297221993ac8cd5bf99cc9eb15fbbd32a4711
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioPlayer:GetWaveformAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioPlayer:GetWaveformAsync(timeRange: NumberRange, samples: int) -> Array
```

Returns a sampling of the waveform data for the loaded
[Asset](Asset%20-%20property.md).

Returns a sampling of the waveform data for the loaded
[Asset](Asset%20-%20property.md), allowing you to check the volume of an
asset over its full duration without playing it. Unlike
[AudioAnalyzer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioAnalyzer.md), which measures volume levels of a live audio stream
in real time, this method analyzes the asset ahead of time, making it
suitable for waverform visualization or logic that needs audio content
before playback begins.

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
sampled waveform, or an empty table if a waveform could not be read.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer#GetWaveformAsync) · [Exact member record](../../../Records/Members/b5526fa7c679adebaa61.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
