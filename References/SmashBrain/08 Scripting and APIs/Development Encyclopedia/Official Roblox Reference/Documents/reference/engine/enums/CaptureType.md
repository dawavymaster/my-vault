---
title: CaptureType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CaptureType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CaptureType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CaptureType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CaptureType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates whether a capture is a screenshot or a video recording.


Indicates whether a capture is a screenshot or a video recording.
[CaptureService](../classes/CaptureService.md) passes this value in
[CaptureService.CaptureBegan](../classes/CaptureService.md) and [CaptureService.CaptureEnded](../classes/CaptureService.md),
and accepts an array of [CaptureType](CaptureType.md) values as the `captureTypeFilters`
argument of [CaptureService:ReadCapturesFromGalleryAsync()](../classes/CaptureService.md).


## Items

### Screenshot

The capture is a screenshot image.


**Value:** 1

### Video

The capture is a video recording.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
