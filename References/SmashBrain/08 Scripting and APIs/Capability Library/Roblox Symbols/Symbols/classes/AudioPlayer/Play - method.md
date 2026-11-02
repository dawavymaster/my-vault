---
title: AudioPlayer:Play — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioPlayer/methods/AudioPlayer:Play
owner: AudioPlayer
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioPlayer.yaml
source_sha256: 7bc31f6fb728b48e6e12b02b7fb1937f497f37fb6ecb408cea723dc6d79c56dc
member_sha256: c9a70e42a27fed2fa36b3f40848af6b495999dccfdb6b03f53d7aa0a2d9ffcf4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioPlayer:Play — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioPlayer:Play(atTime: double?) -> int64?
```

Plays the [AudioPlayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md) from wherever its
[TimePosition](TimePosition%20-%20property.md) is.

Plays the [AudioPlayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md) from wherever its
[TimePosition](TimePosition%20-%20property.md) is. Replicates from server
to client. When `atTime` is provided, the action is scheduled against
[GetMixerTime()](../SoundService/GetMixerTime%20-%20method.md) for sample-accurate,
framerate-independent timing — useful for rhythm games or any scenario
where audio changes must align precisely with a beat.

### Parameters

**atTime** — `double?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A specific time, based on
[GetMixerTime](../SoundService/GetMixerTime%20-%20method.md), that this
`AudioPlayer` should begin playing at.

### Returns

**Result 1** — `int64?`

If `atTime` was provided, a unique ID, which can be passed to
[Cancel()](Cancel%20-%20method.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer#Play) · [Exact member record](../../../Records/Members/b068f5b516b36d4a343b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
