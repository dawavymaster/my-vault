---
title: MDN — RTCEncodedVideoFrame
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2522357a22cbc0eed9cb27ca3eaab7436fdff40ca76f1844f1666712af3f0a25
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 421
---

# MDN — RTCEncodedVideoFrame

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCEncodedAudioFrame](Web-API-RTCEncodedAudioFrame--7062473c3b.md) · [RTCEncodedVideoFrame: RTCEncodedVideoFrame() constructor](Web-API-RTCEncodedVideoFrame-RTCEncodedVideoFrame--ac6c6b047f.md) · [RTCEncodedVideoFrame: getMetadata() method](Web-API-RTCEncodedVideoFrame-getMetadata--69d3bcf5c8.md) · [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) · [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) · [TransformStream](Web-API-TransformStream--11290d7e0d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcencodedvideoframe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcencodedvideoframe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCEncodedVideoFrame`

## Reference text

*[worker availability: see upstream page]*

The **`RTCEncodedVideoFrame`** of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) represents an encoded video frame in the WebRTC receiver or sender pipeline, which may be modified using a [WebRTC Encoded Transform](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md).

## Constructor

- [RTCEncodedVideoFrame()](Web-API-RTCEncodedVideoFrame-RTCEncodedVideoFrame--ac6c6b047f.md)
  - : Copy constructor. Creates a new and independent `RTCEncodedVideoFrame` object from another frame, optionally overwriting some of the copied metadata.

## Instance properties

- [RTCEncodedVideoFrame.type](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame/type) *[read-only]*
  - : Returns whether the current frame is a key frame or a delta frame.
- [RTCEncodedVideoFrame.timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame/timestamp) *[read-only]* *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns the timestamp at which sampling of the frame started.
- [RTCEncodedVideoFrame.data](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame/data)
  - : Return a buffer containing the encoded frame data.

## Instance methods

- [RTCEncodedVideoFrame.getMetadata()](Web-API-RTCEncodedVideoFrame-getMetadata--69d3bcf5c8.md)
  - : Returns the metadata associated with the frame.

## Description

Raw video data is generated as a sequence of frames, where each frame is a 2 dimensional array of pixel values.
Video encoders transform this raw input into a compressed representation of the original for transmission and storage.
A common approach is to send "key frames" that contain enough information to reproduce a whole image at a relatively low rate, and between key frames to send many much smaller "delta frames" that just encode the changes since the previous frame.

There are many different codecs, such as H.264, VP8, and VP9, each that have a different encoding processes and configuration, which offer different trade-offs between compression efficiency and video quality.

The **`RTCEncodedVideoFrame`** represents a single frame encoded with a particular video encoder.
The [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame/type) property indicates whether the frame is a "key" or "delta" frame, and you can use the [getMetadata()](Web-API-RTCEncodedVideoFrame-getMetadata--69d3bcf5c8.md) method to get other details about the encoding method.
The [data](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame/data) property provides access to the encoded image data for the frame, which can then be modified ("transformed") when frames are sent or received.

## Examples

### Transforming an encoded video frame

This code snippet shows a handler for the `rtctransform` event in a [Worker](Web-API-Worker--631c914a06.md) that implements a [TransformStream](Web-API-TransformStream--11290d7e0d.md), and pipes encoded frames through it from the `event.transformer.readable` to `event.transformer.writable` (`event.transformer` is a [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md), the worker-side counterpart of [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md)).

If the transformer is inserted into a video stream, the `transform()` method is called with a `RTCEncodedVideoFrame` whenever a new frame is enqueued on `event.transformer.readable`.
The `transform()` method shows how this might be read, modified by inverting the bits, and then enqueued on the controller (this ultimately pipes it through to the `event.transformer.writable`, and then back into the WebRTC pipeline).

```js
addEventListener("rtctransform", (event) => {
  const transform = new TransformStream({
    async transform(encodedFrame, controller) {
      // Reconstruct the original frame.
      const view = new DataView(encodedFrame.data);

      // Construct a new buffer
      const newData = new ArrayBuffer(encodedFrame.data.byteLength);
      const newView = new DataView(newData);

      // Negate all bits in the incoming frame
      for (let i = 0; i < encodedFrame.data.byteLength; ++i) {
        newView.setInt8(i, ~view.getInt8(i));
      }

      encodedFrame.data = newData;
      controller.enqueue(encodedFrame);
    },
  });
  event.transformer.readable
    .pipeThrough(transform)
    .pipeTo(event.transformer.writable);
});
```

Note that more complete examples are provided in [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame)

## See also

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
- [TransformStream](Web-API-TransformStream--11290d7e0d.md)
- [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md)
- [RTCEncodedAudioFrame](Web-API-RTCEncodedAudioFrame--7062473c3b.md)
