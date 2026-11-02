---
title: VideoPlayer.MaximumResolution — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VideoPlayer/properties/VideoPlayer.MaximumResolution
owner: VideoPlayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VideoPlayer.yaml
source_sha256: 1a55c7438f7faf773f9f2727cea9a7643435e77100bd5e731be195b9a1de67a7
member_sha256: cdb900942f995dc31495c0707eceb0d8d644e62b869bc20d3ddf2d99048cdeaa
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VideoPlayer.MaximumResolution — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoPlayer.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#videoplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
VideoPlayer.MaximumResolution: VideoSampleSize
```

Caps the resolution of decoded video frames for this [VideoPlayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoPlayer.md).

The maximum resolution, as an [VideoSampleSize](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/VideoSampleSize.md) value, that the video
decoder produces when playing this [VideoPlayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoPlayer.md). Defaults to
[VideoSampleSize.Full](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/VideoSampleSize.md), which doesn't limit the decoded resolution.
Lower [VideoSampleSize](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/VideoSampleSize.md) values reduce the resolution the decoder
outputs, which can lower memory usage on constrained devices.

**Type:** `VideoSampleSize` — [VideoSampleSize](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/VideoSampleSize.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Hidden"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Playback",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Audio",
    "UI",
    "InternalTest"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VideoPlayer#MaximumResolution) · [Exact member record](../../../Records/Members/9cd9e45317d32e4d3777.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
