---
title: AudioChannelMixer.Layout — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioChannelMixer/properties/AudioChannelMixer.Layout
owner: AudioChannelMixer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioChannelMixer.yaml
source_sha256: 57dbf0ab561868aef36d837626e5c2a99b8c09dbdc9955ace2f3b7f1b224ae7e
member_sha256: 18d4a3e78957e95d307fb6d3577f769139bfdfbd8e45643754c066d25f585f46
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioChannelMixer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioChannelMixer.Layout — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioChannelMixer.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiochannelmixer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioChannelMixer.Layout: AudioChannelLayout
```

Controls the output channel layout to be mixed to.

Controls the output channel layout to be mixed to. The **Input** pin of
[AudioChannelMixer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioChannelMixer.md) is always forwarded "as-is" to **Output**, but
depending on the value of `Layout`:

- For [Mono](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioChannelLayout.md), the **Center** pin consumes
  audio streams.
- For [Stereo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioChannelLayout.md), the **Left** and **Right**
  pins consume audio streams.
- For [Quad](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioChannelLayout.md), the **Left**, **Right**,
  **BackLeft**, and **BackRight** pins consume audio streams.
- [Surround_5](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioChannelLayout.md) is the same as `Quad`,
  plus **Center** consumes an audio stream.
- [Surround_5_1](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioChannelLayout.md) is the same as
  `Surround_5`, plus **Sub** consumes an audio stream.
- [Surround_7_1](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioChannelLayout.md) is the same as
  `Surround_5_1`, plus **SurroundLeft** and **SurroundRight** consume
  audio streams.
- For [Surround_7_1_4](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioChannelLayout.md), all
  secondary input pins consume audio streams.

**Type:** `AudioChannelLayout` — [AudioChannelLayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioChannelLayout.md)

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
  "category": "State",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioChannelMixer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioChannelMixer#Layout) · [Exact member record](../../../Records/Members/b2c092241f7a7c5d5eba.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
