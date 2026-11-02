---
title: VideoDisplay.VideoRectSize — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VideoDisplay/properties/VideoDisplay.VideoRectSize
owner: VideoDisplay
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VideoDisplay.yaml
source_sha256: 235aa61ab0595c445a8f0066abdcfaab9b51c975cf64bde2f23443bdc5b74ca0
member_sha256: 7df139b01cc6817977ea7ba9e6a2131941e3201890fafaacbbbf81a05b08ed86
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoDisplay.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VideoDisplay.VideoRectSize — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoDisplay.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#videodisplay) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotBrowsable"]`.

Owner declared inheritance: [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

### Declaration

```text
VideoDisplay.VideoRectSize: Vector2
```

Determines the size in pixels of the sub-area of a video to be displayed.

Allows the partial display of a video in conjunction with
[VideoRectOffset](VideoRectOffset%20-%20property.md). This property
determines the pixel size of the video area to be displayed. If either
dimension is set to `0`, the entire video is displayed instead.

**Type:** `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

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
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoDisplay.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VideoDisplay#VideoRectSize) · [Exact member record](../../../Records/Members/ad052b5114cc98e299c2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
