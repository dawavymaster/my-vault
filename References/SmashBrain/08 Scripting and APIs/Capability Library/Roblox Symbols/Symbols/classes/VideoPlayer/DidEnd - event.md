---
title: VideoPlayer.DidEnd — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VideoPlayer/events/VideoPlayer.DidEnd
owner: VideoPlayer
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VideoPlayer.yaml
source_sha256: 1a55c7438f7faf773f9f2727cea9a7643435e77100bd5e731be195b9a1de67a7
member_sha256: 1d54dff03ea543898a0f9adf397d81bb86a53835f3cf9d7dcad9985f0295848c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VideoPlayer.DidEnd — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoPlayer.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#videoplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
VideoPlayer.DidEnd()
```

Fires when the [VideoContent](VideoContent%20-%20property.md) has completed
playback and stopped.

Fires after the [VideoPlayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoPlayer.md) has completed playback and stopped.
Note this event does **not** fire for videos with
[Looped](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoPlayer.md) set to `true` since it continues playing
upon reaching its end. This event also does **not** fire when the video is
stopped before playback has completed; for this, use
[VideoPlayer:GetPropertyChangedSignal()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoPlayer.md) on the
[IsPlaying](IsPlaying%20-%20property.md) property.

### Parameters

The upstream declaration lists no parameters.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Audio",
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VideoPlayer#DidEnd) · [Exact member record](../../../Records/Members/3686841659358e7df77f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
