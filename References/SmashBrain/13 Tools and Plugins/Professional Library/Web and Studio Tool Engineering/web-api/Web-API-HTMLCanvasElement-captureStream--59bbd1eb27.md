---
title: 'MDN — HTMLCanvasElement: captureStream() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/captureStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e9f0617d3228b611de0295445156c45bd3c2874ad466953177fe4be5785aacad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — HTMLCanvasElement: captureStream() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasCaptureMediaStreamTrack: requestFrame() method](Web-API-CanvasCaptureMediaStreamTrack-requestFrame--8131285a1e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLMediaElement: captureStream() method](Web-API-HTMLMediaElement-captureStream--3e74a9fdd3.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [Media Capture and Streams API (Media Stream)](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/captureStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcanvaselement/capturestream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcanvaselement/capturestream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLCanvasElement.captureStream`

## Reference text

The **`captureStream()`** method of the [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) interface returns a [MediaStream](Web-API-MediaStream--61019d13ad.md)
which includes a [CanvasCaptureMediaStreamTrack](https://developer.mozilla.org/en-US/docs/Web/API/CanvasCaptureMediaStreamTrack) containing a real-time video capture of the canvas's contents.

## Syntax

```js-nolint
captureStream()
captureStream(frameRate)
```

### Parameters

- `frameRate` *[optional]*
  - : A double-precision floating-point value that indicates the rate of capture of each
    frame. If not set, a new frame will be captured each time the canvas changes; if set
    to `0`, frames will not be captured automatically; instead, they will only
    be captured when the returned track's
    [requestFrame()](Web-API-CanvasCaptureMediaStreamTrack-requestFrame--8131285a1e.md) method is
    called.

### Return value

A reference to a [MediaStream](Web-API-MediaStream--61019d13ad.md) object, which has a single
[CanvasCaptureMediaStreamTrack](https://developer.mozilla.org/en-US/docs/Web/API/CanvasCaptureMediaStreamTrack) in it.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the value of `frameRate` is negative.

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The canvas's bitmap is not origin clean;
    at least some of its contents have or may have been loaded from a site other than the one from which the document itself was loaded.

## Example

```js
// Find the canvas element to capture
const canvasElt = document.querySelector("canvas");

// Get the stream
const stream = canvasElt.captureStream(25); // 25 FPS

// Do things to the stream
// E.g. Send it to another computer using an RTCPeerConnection
//      pc is an RTCPeerConnection created elsewhere
stream.getTracks().forEach((track) => pc.addTrack(track, stream));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/captureStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/captureStream)

## See also

- [HTMLMediaElement.captureStream()](Web-API-HTMLMediaElement-captureStream--3e74a9fdd3.md), which allows capturing a stream
  from a media element.
- [MediaStream](Web-API-MediaStream--61019d13ad.md)
- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
