---
title: AnimationClipFromVideoStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AnimationClipFromVideoStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnimationClipFromVideoStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnimationClipFromVideoStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnimationClipFromVideoStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the current status or final outcome of a video-to-animation
conversion started by
[AssetService:PromptImportAnimationClipFromVideoAsync()](../classes/AssetService.md).


Describes the status of a video-to-animation conversion initiated by
[AssetService:PromptImportAnimationClipFromVideoAsync()](../classes/AssetService.md). Values in this
enum are reported both as progress updates through the method's
`progressCallback` and as the final outcome in the returned tuple.


## Items

### Initializing

The video-to-animation job is being set up on the server.


**Value:** 0

### Pending

The job has been queued on the server and is waiting for processing
resources to become available.


**Value:** 1

### Processing

The server is actively analyzing the video and extracting motion-capture
data to generate the animation clip.


**Value:** 2

### ErrorGeneric

The server-side video processing encountered an unspecified error.


**Value:** 4

### Success

The video was successfully converted into an [AnimationClip](../classes/AnimationClip.md), which
is returned as the second element of the result tuple.


**Value:** 6

### ErrorVideoTooLong

Processing failed because the uploaded video exceeds the maximum allowed
duration (15 seconds).


**Value:** 7

### ErrorNoPersonDetected

Processing failed because no person could be detected in the video; the
video must show a person fully in frame, facing the camera.


**Value:** 8

### ErrorVideoUnstable

Processing failed because the video is too shaky for reliable motion
capture; a more stable recording is required.


**Value:** 9

### Timeout

Processing could not be completed in time, typically due to high request
volume on the video processing backend.


**Value:** 10

### Cancelled

The player declined the consent prompt or provided no input, so the video
upload was not started.


**Value:** 11

### ErrorMultiplePeople

Processing failed because more than one person was detected in the video;
the video must contain a single person fully in frame.


**Value:** 12

### ErrorUploadingVideo

The client-side video upload failed before the video reached the
processing backend.


**Value:** 2001

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
