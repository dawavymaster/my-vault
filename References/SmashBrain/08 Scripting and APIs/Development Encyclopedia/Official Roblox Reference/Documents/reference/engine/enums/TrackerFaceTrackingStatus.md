---
title: TrackerFaceTrackingStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TrackerFaceTrackingStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerFaceTrackingStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TrackerFaceTrackingStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerFaceTrackingStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the current state of face tracking for the device camera used by
`FaceAnimatorService`.


Describes the current state of face tracking as reported by the device camera
tracker. Surfaced through `FaceTrackingStatusEnum`, which defaults to
[TrackerFaceTrackingStatus.FaceTrackingUninitialized](TrackerFaceTrackingStatus.md) until the tracker
starts running.


## Items

### FaceTrackingSuccess

Face tracking is active and a face is being tracked successfully.


**Value:** 0

### FaceTrackingNoFaceFound

The tracker is running but no face has been detected in the camera feed.


**Value:** 1

### FaceTrackingUnknown

The face tracking state is indeterminate or could not be mapped to a known
status.


**Value:** 2

### FaceTrackingLost

Face tracking was previously active but the face has been lost from the
camera feed.


**Value:** 3

### FaceTrackingHasTrackingError

Face tracking is active but has encountered an error that prevents
reliable pose estimation.


**Value:** 4

### FaceTrackingIsOccluded

A face is detected but is partially or fully occluded, reducing tracking
reliability.


**Value:** 5

### FaceTrackingUninitialized

Face tracking has not yet been initialized; this is the default state
before the tracker starts.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
