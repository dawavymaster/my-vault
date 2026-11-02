---
title: VideoFrame.Playing — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VideoFrame/properties/VideoFrame.Playing
owner: VideoFrame
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VideoFrame.yaml
source_sha256: 0a1984d9b1148bddea21705f52789d59eeadbc381d9bb29b2f1b4486bd751c67
member_sha256: 0d0c7ca1679153efeeed01b8ff50595f085b4f0f8bbe26809e632c093b6ce25c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoFrame.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VideoFrame.Playing — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoFrame.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#videoframe) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

### Declaration

```text
VideoFrame.Playing: boolean
```

Indicates whether the [VideoFrame.Video](Video%20-%20property.md) is currently playing. It
can be set to start or pause playback.

This property indicates whether the [VideoFrame.Video](Video%20-%20property.md) is currently
playing. It can be set to start or pause playback as an alternative to the
[VideoFrame:Play()](Play%20-%20method.md) and [VideoFrame:Pause()](Pause%20-%20method.md) functions.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Video",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Audio",
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoFrame.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VideoFrame#Playing) · [Exact member record](../../../Records/Members/bd7cccafd39cdeb56ab3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
