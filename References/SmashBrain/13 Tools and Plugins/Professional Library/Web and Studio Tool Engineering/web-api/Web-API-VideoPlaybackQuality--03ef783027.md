---
title: MDN — VideoPlaybackQuality
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VideoPlaybackQuality
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2bbdf8c2c297650fe07f3f508280dc19f91a09ddd4b89d72caa575f96f182e17
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
---

# MDN — VideoPlaybackQuality

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) · [VideoPlaybackQuality: droppedVideoFrames property](Web-API-VideoPlaybackQuality-droppedVideoFrames--4cc98f43ce.md) · [VideoPlaybackQuality: totalVideoFrames property](Web-API-VideoPlaybackQuality-totalVideoFrames--8b50caec2f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VideoPlaybackQuality) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoplaybackquality/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoplaybackquality/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.VideoPlaybackQuality`

## Reference text

A **`VideoPlaybackQuality`** object is returned by the [HTMLVideoElement.getVideoPlaybackQuality()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/getVideoPlaybackQuality) method and contains metrics that can be used to determine the playback quality of a video.

## Instance properties

_The `VideoPlaybackQuality` interface doesn't inherit properties from any other interfaces._

- [creationTime](https://developer.mozilla.org/en-US/docs/Web/API/VideoPlaybackQuality/creationTime) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) containing the time in milliseconds between the start of the navigation and the creation of the object.
- [droppedVideoFrames](Web-API-VideoPlaybackQuality-droppedVideoFrames--4cc98f43ce.md) *[read-only]*
  - : An `unsigned long` giving the number of video frames dropped since the creation of the associated [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md).
- [totalVideoFrames](Web-API-VideoPlaybackQuality-totalVideoFrames--8b50caec2f.md) *[read-only]*
  - : An `unsigned long` giving the number of video frames created and dropped since the creation of the associated [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md).

### Obsolete properties

- [corruptedVideoFrames](https://developer.mozilla.org/en-US/docs/Web/API/VideoPlaybackQuality/corruptedVideoFrames) *[read-only]* *[deprecated]*
  - : An `unsigned long` giving the number of video frames corrupted since the creation of the associated [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md). A corrupted frame may be created or dropped.
- [totalFrameDelay](https://developer.mozilla.org/en-US/docs/Web/API/VideoPlaybackQuality/totalFrameDelay) *[read-only]* *[deprecated]* [Upstream template: Non-standard_Inline]
  - : A `double` containing the sum of the frame delay since the creation of the associated [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md). The frame delay is the difference between a frame's theoretical presentation time and its effective display time.

## Instance methods

_The `VideoPlaybackQuality` interface has no methods, and does not inherit any._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoPlaybackQuality)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoPlaybackQuality)

## See also

- The [HTMLVideoElement.getVideoPlaybackQuality()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/getVideoPlaybackQuality) method to get a `VideoPlaybackQuality` object
- [MediaSource](Web-API-MediaSource--4eaee48aa6.md)
- [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)
