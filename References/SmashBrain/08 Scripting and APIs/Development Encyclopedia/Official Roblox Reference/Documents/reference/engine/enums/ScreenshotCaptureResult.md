---
title: ScreenshotCaptureResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ScreenshotCaptureResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScreenshotCaptureResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScreenshotCaptureResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScreenshotCaptureResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the result of a screenshot capture initiated by
[CaptureService:TakeScreenshotCaptureAsync()](../classes/CaptureService.md).


The ScreenshotCaptureResult enum describes the result of a screenshot capture
initiated through [CaptureService:TakeScreenshotCaptureAsync()](../classes/CaptureService.md). It is
passed as the first argument to the `onCaptureReady` callback.


## Items

### Success

The screenshot capture completed successfully.


**Value:** 0

### OtherError

The screenshot capture failed due to an unspecified error.


**Value:** 1

### NoDeviceSupport

The device does not support screenshot captures.


**Value:** 2

### NoSpaceOnDevice

The device does not have enough storage space to save the screenshot
capture.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
