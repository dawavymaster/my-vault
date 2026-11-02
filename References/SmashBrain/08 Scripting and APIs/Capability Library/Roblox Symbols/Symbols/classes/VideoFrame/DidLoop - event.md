---
title: VideoFrame.DidLoop — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VideoFrame/events/VideoFrame.DidLoop
owner: VideoFrame
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VideoFrame.yaml
source_sha256: 0a1984d9b1148bddea21705f52789d59eeadbc381d9bb29b2f1b4486bd751c67
member_sha256: 338d6d6ecaf4f8628533f80ca90f2d68204250f1be7eb4b542ad5851ee08bb6e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoFrame.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VideoFrame.DidLoop — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoFrame.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#videoframe) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

### Declaration

```text
VideoFrame.DidLoop(video: string)
```

Fires whenever the [VideoFrame.Video](Video%20-%20property.md) loops.

An event that fires whenever the [VideoFrame.Video](Video%20-%20property.md) loops. Returns
the content ID of the video.

### Parameters

**video** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The content ID of the video that looped.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoFrame.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VideoFrame#DidLoop) · [Exact member record](../../../Records/Members/ef155db3f4c6ad2bf999.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
