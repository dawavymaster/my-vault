---
title: CameraSpeedAdjustBinding — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CameraSpeedAdjustBinding.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CameraSpeedAdjustBinding.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CameraSpeedAdjustBinding

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CameraSpeedAdjustBinding.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls which input gesture adjusts the Studio camera's fly speed while
navigating.


Controls which mouse-and-keyboard gesture is used to adjust the Studio
camera's fly speed while navigating in the 3D viewport. The selected binding
intercepts the mouse scroll wheel (or touchpad pan gesture) when the
designated modifier is active, changing camera speed instead of zooming. This
setting is exposed in Studio's **Camera** preferences as
`Camera Speed Adjust Binding` and defaults to
[CameraSpeedAdjustBinding.RmbScroll](CameraSpeedAdjustBinding.md).


## Items

### None

No input gesture is bound to camera speed adjustment; the scroll wheel
always zooms.


**Value:** 0

### RmbScroll

Scrolling while holding the right mouse button adjusts the camera fly
speed instead of zooming.


**Value:** 1

### AltScroll

Scrolling while holding Alt adjusts the camera fly speed instead of
zooming.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
