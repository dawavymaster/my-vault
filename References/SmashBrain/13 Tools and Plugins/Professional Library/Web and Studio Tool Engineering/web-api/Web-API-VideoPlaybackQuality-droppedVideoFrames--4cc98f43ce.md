---
title: 'MDN — VideoPlaybackQuality: droppedVideoFrames property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VideoPlaybackQuality/droppedVideoFrames
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2a0c231c32628f55e01ca78c8ab6ae54c7c5c1dd7fdc2149f408bcb33d659de6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — VideoPlaybackQuality: droppedVideoFrames property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [VideoPlaybackQuality](Web-API-VideoPlaybackQuality--03ef783027.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VideoPlaybackQuality/droppedVideoFrames) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoplaybackquality/droppedvideoframes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoplaybackquality/droppedvideoframes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.VideoPlaybackQuality.droppedVideoFrames`

## Reference text

The read-only **`droppedVideoFrames`**
property of the [VideoPlaybackQuality](Web-API-VideoPlaybackQuality--03ef783027.md) interface returns the number of
video frames which have been dropped rather than being displayed since the last time
the media was loaded into the [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md).

## Value

An unsigned 64-bit value indicating the number of frames that have been dropped since
the last time the media in the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element was loaded or reloaded.
This information can be used to determine whether or not to downgrade the video stream
to avoid dropping frames.

Frames are typically dropped either before or after decoding them, when it's determined
that it will not be possible to draw them to the screen at the correct time.

## Examples

This example calls [getVideoPlaybackQuality()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/getVideoPlaybackQuality) to obtain a [VideoPlaybackQuality](Web-API-VideoPlaybackQuality--03ef783027.md) object,
then determines what percentage of frames have been dropped. That value is then
presented in an element for the user's reference.

```js
const videoElem = document.getElementById("my_vid");
const percentElem = document.getElementById("percent");
const quality = videoElem.getVideoPlaybackQuality();

const dropPercent =
  (quality.droppedVideoFrames / quality.totalVideoFrames) * 100;
percentElem.innerText = Math.trunc(dropPercent).toString(10);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoPlaybackQuality/droppedVideoFrames)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoPlaybackQuality/droppedVideoFrames)

## See also

- The [HTMLVideoElement.getVideoPlaybackQuality()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/getVideoPlaybackQuality) method, which creates
  and returns `VideoPlaybackQuality` objects
