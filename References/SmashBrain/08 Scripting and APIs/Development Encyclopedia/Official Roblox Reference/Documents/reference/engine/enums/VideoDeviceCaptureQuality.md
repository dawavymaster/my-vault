---
title: VideoDeviceCaptureQuality — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VideoDeviceCaptureQuality.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VideoDeviceCaptureQuality.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VideoDeviceCaptureQuality

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VideoDeviceCaptureQuality.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the capture resolution and frame rate used by a `VideoDeviceInput`
when reading from a camera device.


Specifies the capture resolution and frame rate used by a `VideoDeviceInput`
when reading from a camera device. Set via the `CaptureQuality` property. The
actual resolution and frame rate for each value are optimized per platform.


## Items

### Default

The default capture quality.


**Value:** 0

### Low

Captures at a reduced quality to lower resource usage on constrained or
mobile platforms.


**Value:** 1

### Medium

Captures at a balanced quality suitable for most use cases.


**Value:** 2

### High

Captures at the highest available quality.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
