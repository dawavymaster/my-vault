---
title: ModerationService:CreateReviewableContentKey — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ModerationService/methods/ModerationService:CreateReviewableContentKey
owner: ModerationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ModerationService.yaml
source_sha256: 5e3fd04f440176f3cb8ac899c585e24bc6313f6947433a8745c37f1c8b6918e8
member_sha256: 725732ebf0853b8b46b6498c0ff81077d80c29c2d860ab5f3d9dff2660902779
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ModerationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ModerationService:CreateReviewableContentKey — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ModerationService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#moderationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ModerationService:CreateReviewableContentKey(content: Content) -> string
```

Returns an opaque key that identifies a screenshot or video capture for
use with
[CreateReviewableContentAsync()](CreateReviewableContentAsync%20-%20method.md).

Produces an opaque key that describes a single capture so it can be
submitted to
[CreateReviewableContentAsync()](CreateReviewableContentAsync%20-%20method.md).

The `content` must reference a supported capture (a temporary content URI
produced by [CaptureService:CaptureScreenshot()](../CaptureService/CaptureScreenshot%20-%20method.md), a
[ScreenshotCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenshotCapture.md) object, or a [VideoCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoCapture.md) object). Any
other content raises an error.

### Parameters

**content** — `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) referring to a screenshot or video capture (a
temporary URI from [CaptureService:CaptureScreenshot()](../CaptureService/CaptureScreenshot%20-%20method.md), a
[ScreenshotCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenshotCapture.md), or a [VideoCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoCapture.md)).

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

An opaque content key identifying the capture.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Consequences"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ModerationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ModerationService#CreateReviewableContentKey) · [Exact member record](../../../Records/Members/d1df231cabe8b1506bdc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
