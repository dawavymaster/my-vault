---
title: MDN — VideoFrame
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8e9eba8f43ce1d75f1e144b67aeebf65e0701510b50b5db06ccf5e96983ef7df
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 397
---

# MDN — VideoFrame

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [MediaStreamTrackProcessor](Web-API-MediaStreamTrackProcessor--e7da6f5fd0.md) · [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) · [VideoFrame: VideoFrame() constructor](Web-API-VideoFrame-VideoFrame--fb6473eccd.md) · [VideoFrame: allocationSize() method](Web-API-VideoFrame-allocationSize--f8eefdfe47.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoframe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoframe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.VideoFrame`

## Reference text

*[worker availability: see upstream page]*

The **`VideoFrame`** interface of the [Web Codecs API](Web-API-WebCodecs_API--48ebf29e08.md) represents a frame of a video.

`VideoFrame` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

## Description

A `VideoFrame` object can be created or accessed in a number of ways. The [MediaStreamTrackProcessor](Web-API-MediaStreamTrackProcessor--e7da6f5fd0.md) breaks a media track into individual `VideoFrame` objects.

A `VideoFrame` is an image source and has a constructor that accepts any other canvas source (
an [SVGImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement),
an [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md),
an [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md),
an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap),
an [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md),
or another `VideoFrame`).
This means that a frame can be created from an image or video element.

A second constructor enables the creation of a `VideoFrame` from its binary pixel representation in an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md).

Created frames may then be turned into a media track, for example with the [MediaStreamTrackGenerator](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackGenerator) interface that creates a media track from a stream of frames.

## Constructor

- [VideoFrame()](Web-API-VideoFrame-VideoFrame--fb6473eccd.md)
  - : Creates a new `VideoFrame` object.

## Instance properties

- [VideoFrame.format](Web-API-VideoFrame-format--f14ef23b4b.md) *[read-only]*
  - : Returns the pixel format of the `VideoFrame`.
- [VideoFrame.codedWidth](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/codedWidth) *[read-only]*
  - : Returns the width of the `VideoFrame` in pixels, potentially including non-visible padding, and prior to considering potential ratio adjustments.
- [VideoFrame.codedHeight](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/codedHeight) *[read-only]*
  - : Returns the height of the `VideoFrame` in pixels, potentially including non-visible padding, and prior to considering potential ratio adjustments.
- [VideoFrame.codedRect](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/codedRect) *[read-only]*
  - : Returns a [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly) with the width and height matching `codedWidth` and `codedHeight`.
- [VideoFrame.visibleRect](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/visibleRect) *[read-only]*
  - : Returns a [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly) describing the visible rectangle of pixels for this `VideoFrame`.
- [VideoFrame.displayWidth](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/displayWidth) *[read-only]*
  - : Returns the width of the `VideoFrame` when displayed after applying [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) adjustments.
- [VideoFrame.displayHeight](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/displayHeight) *[read-only]*
  - : Returns the height of the `VideoFrame` when displayed after applying aspect ratio adjustments.
- [VideoFrame.duration](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/duration) *[read-only]*
  - : Returns an integer indicating the duration of the video in microseconds.
- [VideoFrame.timestamp](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/timestamp) *[read-only]*
  - : Returns an integer indicating the timestamp of the video in microseconds.
- [VideoFrame.colorSpace](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/colorSpace) *[read-only]*
  - : Returns a [VideoColorSpace](https://developer.mozilla.org/en-US/docs/Web/API/VideoColorSpace) object.
- [VideoFrame.flip](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/flip) *[read-only]* *[experimental]*
  - : Returns whether the `VideoFrame` is horizontally mirrored.
- [VideoFrame.rotation](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/rotation) *[read-only]* *[experimental]*
  - : Returns the rotation (0, 90, 180, or 270) in degrees clockwise applied to the `VideoFrame`. Arbitrary numbers (including negatives) are rounded to the next quarter turn.

## Instance methods

- [VideoFrame.allocationSize()](Web-API-VideoFrame-allocationSize--f8eefdfe47.md)
  - : Returns the number of bytes required to hold the `VideoFrame` as filtered by options passed into the method.
- [VideoFrame.copyTo()](Web-API-VideoFrame-copyTo--519d7af5a8.md)
  - : Copies the contents of the `VideoFrame` to an `ArrayBuffer`.
- [VideoFrame.clone()](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/clone)
  - : Creates a new `VideoFrame` object with reference to the same media resource as the original.
- [VideoFrame.close()](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/close)
  - : Clears all states and releases the reference to the media resource.
- [VideoFrame.metadata()](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/metadata) *[experimental]*
  - : Returns the metadata associated with the `VideoFrame`.

## Examples

In the following example frames are returned from a [MediaStreamTrackProcessor](Web-API-MediaStreamTrackProcessor--e7da6f5fd0.md), then encoded. See the full example and read more about it in the article [Video processing with WebCodecs](https://developer.chrome.com/docs/web-platform/best-practices/webcodecs).

```js
let frameCounter = 0;

const track = stream.getVideoTracks()[0];
const mediaProcessor = new MediaStreamTrackProcessor(track);

const reader = mediaProcessor.readable.getReader();
while (true) {
  const result = await reader.read();
  if (result.done) break;

  let frame = result.value;
  if (encoder.encodeQueueSize > 2) {
    // Too many frames in flight, encoder is overwhelmed
    // let's drop this frame.
    frame.close();
  } else {
    frameCounter++;
    const insertKeyframe = frameCounter % 150 === 0;
    encoder.encode(frame, { keyFrame: insertKeyframe });
    frame.close();
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame)

## See also

- [Video processing with WebCodecs](https://developer.chrome.com/docs/web-platform/best-practices/webcodecs)
- [WebCodecs examples](https://w3c.github.io/webcodecs/samples/)
