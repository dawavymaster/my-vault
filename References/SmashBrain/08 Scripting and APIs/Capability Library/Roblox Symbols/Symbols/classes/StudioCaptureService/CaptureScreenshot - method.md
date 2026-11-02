---
title: StudioCaptureService:CaptureScreenshot — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioCaptureService/methods/StudioCaptureService:CaptureScreenshot
owner: StudioCaptureService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioCaptureService.yaml
source_sha256: 915cb8ea15a506416657c68a0b90f9ba4fad76bf3c40a03ff9ae89e7c9acf544
member_sha256: c71f07345d268cd45857942e1774eb57586bac2183e9e486ca344ec98c5fcb55
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioCaptureService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioCaptureService:CaptureScreenshot — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioCaptureService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studiocaptureservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioCaptureService:CaptureScreenshot(screenshotOptions: Dictionary) -> StudioScreenshotCapture
```

Captures a screenshot of the active place according to the provided
options.

Captures a screenshot of the active [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) according to
`screenshotOptions` and returns a [StudioScreenshotCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioScreenshotCapture.md) in the
requested format. If an image of the requested size cannot be captured at
the requested position, the capture fails rather than clipping the image.

The `screenshotOptions` dictionary accepts the following keys:

- `Position` — a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) top-left offset of the captured
  region. Must be non-negative and defaults to `(0, 0)`.
- `CaptureSize` — a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) size of the region to capture. Both
  components must be positive.
- `OutputSize` — a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) size of the returned image. Both
  components must be positive; when it differs from `CaptureSize`,
  `ResampleMode` must also be provided.
- `ResampleMode` — the resampling filter used when `OutputSize` differs
  from `CaptureSize`.
- `Format` — an [StudioCaptureScreenshotFormat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureScreenshotFormat.md) for the returned
  buffer. Defaults to [StudioCaptureScreenshotFormat.RGBA8](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureScreenshotFormat.md).
- `UICaptureMode` — an [UICaptureMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UICaptureMode.md) controlling whether UI is
  included in the capture. Defaults to [UICaptureMode.All](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UICaptureMode.md).

The returned [StudioScreenshotCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioScreenshotCapture.md) is populated asynchronously:
its image buffer becomes available only after the capture and encoding
complete, and any errors are reported on the capture object.

### Parameters

**screenshotOptions** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary of options controlling the capture, such as `Position`,
`CaptureSize`, `OutputSize`, `ResampleMode`, `Format`, and
`UICaptureMode`.

### Returns

**Result 1** — `StudioScreenshotCapture` — [StudioScreenshotCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioScreenshotCapture.md)

A [StudioScreenshotCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioScreenshotCapture.md) that holds the requested image in
the requested format.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioCaptureService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioCaptureService#CaptureScreenshot) · [Exact member record](../../../Records/Members/3458fca8d8b0f9399e1a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
