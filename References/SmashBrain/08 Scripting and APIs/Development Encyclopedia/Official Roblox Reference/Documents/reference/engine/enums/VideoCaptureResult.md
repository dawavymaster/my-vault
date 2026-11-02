---
title: VideoCaptureResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VideoCaptureResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VideoCaptureResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VideoCaptureResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VideoCaptureResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates whether a video capture session ended successfully or the reason it
was interrupted.


Passed as the `result` argument of `UserVideoCaptureFailed` when a video
capture session ends. [VideoCaptureResult.Success](VideoCaptureResult.md) means the capture
completed normally; other values identify why recording stopped.


## Items

### Success

Video capture ended normally without any errors.


**Value:** 0

### OtherError

Video capture stopped due to an unspecified internal error.


**Value:** 1

### ScreenSizeChanged

Video capture was interrupted because the screen dimensions changed while
recording was in progress.


**Value:** 2

### TimeLimitReached

Video capture was stopped automatically because the maximum allowed
recording duration was reached.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
