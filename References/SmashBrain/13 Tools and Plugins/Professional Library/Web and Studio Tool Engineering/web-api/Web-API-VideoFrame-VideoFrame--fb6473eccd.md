---
title: 'MDN — VideoFrame: VideoFrame() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/VideoFrame
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 71dea77c4fc8e483f509737294d237977818838d8ceb4f0bcab444e64d4975b0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 737
---

# MDN — VideoFrame: VideoFrame() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) · [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) · [VideoFrame: format property](Web-API-VideoFrame-format--f14ef23b4b.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/VideoFrame) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoframe/videoframe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoframe/videoframe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.VideoFrame.VideoFrame`

## Reference text

*[worker availability: see upstream page]*

The **`VideoFrame()`** constructor creates a new [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) object representing a frame of a video.

## Syntax

```js-nolint
new VideoFrame(image)
new VideoFrame(image, options)

new VideoFrame(data, options)
```

### Parameters

The first type of constructor creates a new [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) from an image. Its parameters are:

- `image`
  - : An image containing the image data for the new `VideoFrame`. It can be one of the following objects:
    an [SVGImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement),
    an [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md),
    an [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md),
    an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap),
    an [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md),
    or another [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md).
- `options` *[optional]*
  - : An object containing the following:
    - `alpha` *[optional]*
      - : A string, describing how the user agent should behave when dealing with alpha channels. The default value is "keep".
        - `"keep"`: Indicates that the user agent should preserve alpha channel data.
        - `"discard"`: Indicates that the user agent should ignore or remove alpha channel data.
    - `displayHeight` *[optional]*
      - : The height of the `VideoFrame` when displayed after applying aspect-ratio adjustments.
    - `displayWidth` *[optional]*
      - : The width of the `VideoFrame` when displayed after applying aspect-ratio adjustments.
    - `duration` *[optional]*
      - : An integer representing the duration of the frame in microseconds.
    - `flip` *[optional]*
      - : A boolean. If `true`, horizontal mirroring is applied. Defaults to `false`.
    - `metadata` *[optional]*
      - : An object containing metadata describing the video frame, specified by the [WebCodecs VideoFrame Metadata Registry](https://w3c.github.io/webcodecs/video_frame_metadata_registry.html), which can contain the following properties:
        - `rtpTimestamp` *[optional]*
          - : The RTP timestamp of the corresponding encoded frame. Only video frames originating from [WebRTC](Web-API-WebRTC_API--69874c4967.md) sources should have `rtpTimestamp` metadata set.

        > [!NOTE]
        > A video frame's `metadata` can be returned using the [VideoFrame.metadata()](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/metadata) method.

    - `rotation` *[optional]*
      - : An integer representing the rotation (0, 90, 180, or 270) in degrees clockwise. Defaults to `0`. Arbitrary numbers (including negatives) are rounded to the next quarter turn.
    - `timestamp`
      - : An integer representing the timestamp of the frame in microseconds.
    - `visibleRect` *[optional]*
      - : An object representing the visible rectangle of the `VideoFrame`, containing the following:
        - `x`
          - : The x-coordinate.
        - `y`
          - : The y-coordinate.
        - `width`
          - : The width of the frame.
        - `height`
          - : The height of the frame.

The second type of constructor creates a new [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) from an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md). Its parameters are:

- `data`
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) containing the data for the new `VideoFrame`.
- `options`
  - : An object containing the following:
    - `codedHeight`
      - : Height of the `VideoFrame` in pixels, potentially including non-visible padding, and prior to considering potential ratio adjustments.
    - `codedWidth`
      - : Width of the `VideoFrame` in pixels, potentially including non-visible padding, and prior to considering potential ratio adjustments.
    - `colorSpace`
      - : An object representing the color space of the `VideoFrame`, containing the following:
        - `primaries`
          - : A string representing the video color primaries, described on the page for the [VideoColorSpace.primaries](https://developer.mozilla.org/en-US/docs/Web/API/VideoColorSpace/primaries) property.
        - `transfer`
          - : A string representing the video color transfer function, described on the page for the [VideoColorSpace.transfer](https://developer.mozilla.org/en-US/docs/Web/API/VideoColorSpace/transfer) property.
        - `matrix`
          - : A string representing the video color matrix, described on the page for the [VideoColorSpace.matrix](https://developer.mozilla.org/en-US/docs/Web/API/VideoColorSpace/matrix) property.
        - `fullRange`
          - : A Boolean. If `true`, indicates that full-range color values are used.
    - `displayHeight` *[optional]*
      - : The height of the `VideoFrame` when displayed after applying aspect ratio adjustments.
    - `displayWidth` *[optional]*
      - : The width of the `VideoFrame` when displayed after applying aspect ratio adjustments.
    - `duration` *[optional]*
      - : An integer representing the duration of the frame in microseconds.
    - `flip` *[optional]*
      - : A boolean. If `true`, horizontal mirroring is applied. Defaults to `false`.
    - `format`
      - : A string representing the video pixel format. One of the following strings, which are fully described on the page for the [format](Web-API-VideoFrame-format--f14ef23b4b.md) property:
        - `"I420"`
        - `"I420A"`
        - `"I422"`
        - `"I444"`
        - `"NV12"`
        - `"RGBA"`
        - `"RGBX"`
        - `"BGRA"`
        - `"BGRX"`
    - `layout` *[optional]*
      - : A list containing the following values for each plane in the `VideoFrame`:
        - `offset`
          - : An integer representing the offset in bytes where the given plane begins.
        - `stride`
          - : An integer representing the number of bytes, including padding, used by each row of the plane.
            Planes may not overlap. If no `layout` is specified, the planes will be tightly packed.
    - `metadata` *[optional]*
      - : An object containing metadata describing the video frame, specified by the [WebCodecs VideoFrame Metadata Registry](https://w3c.github.io/webcodecs/video_frame_metadata_registry.html), which can contain the following properties:
        - `rtpTimestamp` *[optional]*
          - : The RTP timestamp of the corresponding encoded frame.
    - `rotation` *[optional]*
      - : An integer representing the rotation (0, 90, 180, or 270) in degrees clockwise. Defaults to `0`. Arbitrary numbers (including negatives) are rounded to the next quarter turn.
    - `timestamp`
      - : An integer representing the timestamp of the frame in microseconds.
    - `transfer`
      - : An array of [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)s that `VideoFrame` will detach and take ownership of. If the array contains the [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) backing `data`, `VideoFrame` will use that buffer directly instead of copying from it.
    - `visibleRect` *[optional]*
      - : An object representing the visible rectangle of the `VideoFrame`, containing the following:
        - `x`
          - : The x-coordinate.
        - `y`
          - : The y-coordinate.
        - `width`
          - : The width of the frame.
        - `height`
          - : The height of the frame.

## Examples

The following examples are from the article [Video processing with WebCodecs](https://developer.chrome.com/docs/web-platform/best-practices/webcodecs). In this first example, a `VideoFrame` is created from a canvas.

```js
const cnv = document.createElement("canvas");
// draw something on the canvas
// …
const frameFromCanvas = new VideoFrame(cnv, { timestamp: 0 });
```

In the following example a `VideoFrame` is created from a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md).

```js
const pixelSize = 4;
const init = {
  timestamp: 0,
  codedWidth: 320,
  codedHeight: 200,
  format: "RGBA",
};
const data = new Uint8Array(init.codedWidth * init.codedHeight * pixelSize);
for (let x = 0; x < init.codedWidth; x++) {
  for (let y = 0; y < init.codedHeight; y++) {
    const offset = (y * init.codedWidth + x) * pixelSize;
    data[offset] = 0x7f; // Red
    data[offset + 1] = 0xff; // Green
    data[offset + 2] = 0xd4; // Blue
    data[offset + 3] = 0x0ff; // Alpha
  }
}
init.transfer = [data.buffer];
const frame = new VideoFrame(data, init);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/VideoFrame)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/VideoFrame)
