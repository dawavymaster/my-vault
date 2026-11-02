---
title: VideoCaptureStartedResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VideoCaptureStartedResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VideoCaptureStartedResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VideoCaptureStartedResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VideoCaptureStartedResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the outcome of a video capture start request made through
[CaptureService](../classes/CaptureService.md).


Describes the outcome of a video capture start request initiated via
[CaptureService:StartVideoCaptureAsync()](../classes/CaptureService.md). The value is returned
directly by that method and is also surfaced through the
`UserVideoCaptureStartFailed` event when the result is not
[VideoCaptureStartedResult.Success](VideoCaptureStartedResult.md).


## Items

### Success

Video capture started successfully.


**Value:** 0

### OtherError

Video capture failed due to an unspecified internal error.


**Value:** 1

### CapturingAlready

A video capture session is already in progress and a new one cannot be
started.


**Value:** 2

### NoDeviceSupport

The device does not have the required capture capabilities.


**Value:** 3

### NoSpaceOnDevice

The device does not have sufficient storage space available to begin
capturing video.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
