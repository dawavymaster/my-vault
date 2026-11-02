---
title: DragDetectorDragStyle — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DragDetectorDragStyle.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DragDetectorDragStyle.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DragDetectorDragStyle

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DragDetectorDragStyle.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used with [DragDetector](../classes/DragDetector.md) as the paradigm to generate proposed motion,
given a stream of cursor rays.


Used with [DragDetector](../classes/DragDetector.md) as the paradigm to generate proposed motion,
given a stream of cursor rays.


## Items

### TranslateLine

1D motion along the detector's [Axis](../classes/DragDetector.md), by default
the world **Y** axis.


**Value:** 0

### TranslatePlane

2D motion in the plane **perpendicular** to the detector's
[Axis](../classes/DragDetector.md), by default the world **XZ** plane.


**Value:** 1

### TranslatePlaneOrLine

2D motion in the plane **perpendicular** to the detector's
[Axis](../classes/DragDetector.md) and, when the modifier is active, 1D motion
along the detector's [Axis](../classes/DragDetector.md).


**Value:** 2

### TranslateLineOrPlane

1D motion along the detector's [Axis](../classes/DragDetector.md) and, when
the modifier is active, 2D motion in the plane **perpendicular** to the
detector's [Axis](../classes/DragDetector.md).


**Value:** 3

### TranslateViewPlane

2D motion in the plane perpendicular to the camera's view. In this mode,
the plane is constantly updated, even while dragging, and will always face
the camera's current view.


**Value:** 4

### RotateAxis

Rotation about the detector's [Axis](../classes/DragDetector.md), by default
the world **Y** axis.


**Value:** 5

### RotateTrackball

Trackball rotation, further customized through the
[TrackballRadialPullFactor](../classes/DragDetector.md)
and [TrackballRollFactor](../classes/DragDetector.md)
properties.


**Value:** 6

### Scriptable

Calculates desired motion via a custom function provided through
[SetDragStyleFunction()](../classes/DragDetector.md).


**Value:** 7

### BestForDevice

**TranslatePlaneOrLine** for mouse and gamepad; **TranslatePlane** for
touch; **6DOF** for VR.


**Value:** 8

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
