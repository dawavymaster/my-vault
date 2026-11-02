---
title: UICaptureMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UICaptureMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UICaptureMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UICaptureMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UICaptureMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to determine what UI elements should be captured with
[CaptureService](../classes/CaptureService.md).


Controls which UI layers are composited into screenshots and video captures
taken by [CaptureService](../classes/CaptureService.md). When [UICaptureMode.All](UICaptureMode.md), both
[CoreGui](../classes/CoreGui.md) and [PlayerGui](../classes/PlayerGui.md) elements are rendered into the output.
When [UICaptureMode.None](UICaptureMode.md), no UI is included and the capture shows only
the 3D scene.


## Items

### All

Capture all UI elements.


**Value:** 0

### None

Capture no UI elements.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
