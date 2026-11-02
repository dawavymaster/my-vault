---
title: VideoFrame.VideoContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VideoFrame/properties/VideoFrame.VideoContent
owner: VideoFrame
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VideoFrame.yaml
source_sha256: 0a1984d9b1148bddea21705f52789d59eeadbc381d9bb29b2f1b4486bd751c67
member_sha256: 6064b38346910b058ef912ea285c86dd9f662707a48697030a97f4d295269dd9
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoFrame.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VideoFrame.VideoContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoFrame.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#videoframe) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

### Declaration

```text
VideoFrame.VideoContent: Content
```

The video content a [VideoFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoFrame.md) is associated with, as either an
asset content ID (same value as [Video](Video%20-%20property.md)) or a
direct reference to a [VideoCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoCapture.md) object for local screen
recordings.

The video content a [VideoFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoFrame.md) object is associated with. Setting
this property is equivalent to setting [Video](Video%20-%20property.md), and
reading it returns a content ID equal to [Video](Video%20-%20property.md).

When referencing a video by content ID, build the value with the
corresponding [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) constructor:
[Content.fromAssetId()](../../datatypes/Content/fromAssetId%20-%20constructor.md) for a numeric asset ID, or
[Content.fromUri()](../../datatypes/Content/fromUri%20-%20constructor.md) for an `rbxassetid://` URI.

Unlike [Video](Video%20-%20property.md), which only accepts a content ID
string, `VideoContent` can also hold a direct reference to a
[VideoCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoCapture.md) object, such as one retrieved through
[CaptureService:ReadCapturesFromGalleryAsync()](../CaptureService/ReadCapturesFromGalleryAsync%20-%20method.md). This lets a local
screen recording play back on the `VideoFrame` without first uploading it
to Roblox. Build the value with [Content.fromObject()](../../datatypes/Content/fromObject%20-%20constructor.md), for
example `videoFrame.VideoContent = Content.fromObject(capture)`.

**Type:** `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoFrame.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VideoFrame#VideoContent) · [Exact member record](../../../Records/Members/e9bddffcf5b367115055.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
