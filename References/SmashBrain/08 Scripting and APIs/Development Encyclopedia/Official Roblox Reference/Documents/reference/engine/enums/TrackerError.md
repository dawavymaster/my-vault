---
title: TrackerError — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TrackerError.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerError.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TrackerError

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerError.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Status and error codes reported by the face-tracking subsystem through the
`TrackerError` events on `RTAnimationTracker` and `FaceAnimatorService`.


Passed to `TrackerError` handlers on `RTAnimationTracker` and
`FaceAnimatorService` to indicate why face tracking failed or stopped.
[TrackerError.Ok](TrackerError.md) is a clean state; other values cover initialization,
service availability, video input, or audio input failures.


## Items

### Ok

No error; the tracker is operating normally.


**Value:** 0

### NoService

A required engine service was unavailable when the tracker attempted to
connect.


**Value:** 1

### InitFailed

The tracker failed to create or initialize its tracking session.


**Value:** 2

### NoVideo

Video input is unavailable because no camera device was found or the
camera was disconnected.


**Value:** 3

### VideoError

A generic video error occurred during face-tracking camera input
processing.


**Value:** 4

### VideoNoPermission

The user denied camera permission required for video-based face tracking.


**Value:** 5

### VideoUnsupported

Video-based face tracking is not supported on this device or platform.


**Value:** 6

### NoAudio

Audio input is unavailable because `SoundService` could not be found or
connected.


**Value:** 7

### AudioError

A generic audio error occurred during face-tracking audio input
processing.


**Value:** 8

### AudioNoPermission

The user denied microphone permission required for audio-based face
tracking.


**Value:** 9

### UnsupportedDevice

The current device or platform does not support face tracking.


**Value:** 10

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
