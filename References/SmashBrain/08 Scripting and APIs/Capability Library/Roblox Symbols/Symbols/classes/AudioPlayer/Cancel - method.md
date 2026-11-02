---
title: AudioPlayer:Cancel — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioPlayer/methods/AudioPlayer:Cancel
owner: AudioPlayer
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioPlayer.yaml
source_sha256: 7bc31f6fb728b48e6e12b02b7fb1937f497f37fb6ecb408cea723dc6d79c56dc
member_sha256: 118a9bbc38c6778d293602bd819813e289f971bb298c2780d50f3e0d8a06f600
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioPlayer:Cancel — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPlayer.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioPlayer:Cancel(actionId: int64?) -> boolean
```

Attempts to cancel a pre-planned future `Play` or `Stop` command.

Attempts to cancel a [Play()](Play%20-%20method.md) or
[Stop()](Stop%20-%20method.md) command that was scheduled to occur at a
future time. When [Play()](Play%20-%20method.md) or
[Stop()](Stop%20-%20method.md) is called with an `atTime` argument, the
action is scheduled against
[GetMixerTime()](../SoundService/GetMixerTime%20-%20method.md) and the call returns a
unique `actionId`. Passing that `actionId` to this method prevents the
scheduled action from taking effect.

Returns `true` if the pending action was found and successfully cancelled.
Returns `false` if the action has already occurred, was never scheduled,
or the supplied `actionId` does not correspond to a pending action.

### Parameters

**actionId** — `int64?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The unique-ID of a pre-planned `Play` or `Stop` command.

### Returns

**Result 1** — `boolean`

Whether the cancellation was successful. Returns false if the action
has already occurred, or otherwise does not exist.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer#Cancel) · [Exact member record](../../../Records/Members/662eabc6e8cff4115dc1.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
