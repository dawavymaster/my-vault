---
title: StudioCaptureScreenshotFormat — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/StudioCaptureScreenshotFormat.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StudioCaptureScreenshotFormat.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StudioCaptureScreenshotFormat

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StudioCaptureScreenshotFormat.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the pixel format of the image buffer stored in a
[StudioScreenshotCapture](../classes/StudioScreenshotCapture.md) object.


Specifies the pixel format used when
[StudioCaptureService:CaptureScreenshot()](../classes/StudioCaptureService.md) stores the captured image.
Pass this value as the `Format` key in the options table to
[StudioCaptureService:CaptureScreenshot()](../classes/StudioCaptureService.md); it is then reflected as the
read-only [StudioScreenshotCapture.BufferFormat](../classes/StudioScreenshotCapture.md) property. When `Format`
is omitted, the capture defaults to
[StudioCaptureScreenshotFormat.RGBA8](StudioCaptureScreenshotFormat.md).


## Items

### RGBA8

The buffer contains raw, uncompressed RGBA pixel data with 8 bits per
channel (4 bytes per pixel).


**Value:** 0

### PNG

The buffer contains a complete PNG-encoded image.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
