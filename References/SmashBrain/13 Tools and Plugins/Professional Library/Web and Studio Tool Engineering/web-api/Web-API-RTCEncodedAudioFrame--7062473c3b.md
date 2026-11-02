---
title: MDN — RTCEncodedAudioFrame
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedAudioFrame
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa97f3c5bbedd9159b8a4d0907ff3710eb7c4edaae3dec3d740b72162e55562a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 282
---

# MDN — RTCEncodedAudioFrame

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCEncodedAudioFrame: RTCEncodedAudioFrame() constructor](Web-API-RTCEncodedAudioFrame-RTCEncodedAudioFrame--b5cf24f811.md) · [RTCEncodedAudioFrame: getMetadata() method](Web-API-RTCEncodedAudioFrame-getMetadata--f6d6e5f1e2.md) · [RTCEncodedVideoFrame](Web-API-RTCEncodedVideoFrame--a89288c1e8.md) · [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) · [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) · [TransformStream](Web-API-TransformStream--11290d7e0d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedAudioFrame) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcencodedaudioframe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcencodedaudioframe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCEncodedAudioFrame`

## Reference text

*[worker availability: see upstream page]*

The **`RTCEncodedAudioFrame`** of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) represents an encoded audio frame in the WebRTC receiver or sender pipeline, which may be modified using a [WebRTC Encoded Transform](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md).

The interface provides methods and properties to get metadata about the frame, allowing its format and order in the sequence of frames to be determined.
The `data` property gives access to the encoded frame data as a buffer, which might be encrypted, or otherwise modified by a transform.

## Constructor

- [RTCEncodedAudioFrame()](Web-API-RTCEncodedAudioFrame-RTCEncodedAudioFrame--b5cf24f811.md)
  - : Copy constructor. Creates a new and independent `RTCEncodedAudioFrame` object from a frame, optionally overwriting some of the copied metadata.

## Instance properties

- [RTCEncodedAudioFrame.timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedAudioFrame/timestamp) *[read-only]* *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns the timestamp at which sampling of the frame started.
- [RTCEncodedAudioFrame.data](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedAudioFrame/data)
  - : Return a buffer containing the encoded frame data.

## Instance methods

- [RTCEncodedAudioFrame.getMetadata()](Web-API-RTCEncodedAudioFrame-getMetadata--f6d6e5f1e2.md)
  - : Returns the metadata associated with the frame.

## Examples

### Transforming an encoded audio frame

This code snippet shows a handler for the `rtctransform` event in a [Worker](Web-API-Worker--631c914a06.md) that implements a [TransformStream](Web-API-TransformStream--11290d7e0d.md), and pipes encoded frames through it from the `event.transformer.readable` to `event.transformer.writable` (`event.transformer` is a [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md), the worker-side counterpart of [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md)).

If the transformer is inserted into an audio stream, the `transform()` method is called with a `RTCEncodedAudioFrame` whenever a new frame is enqueued on `event.transformer.readable`.
The `transform()` method shows how this might be read, modified using a fictional encryption function, and then enqueued on the controller (this ultimately pipes it through to the `event.transformer.writable`, and then back into the WebRTC pipeline).

```js
addEventListener("rtctransform", (event) => {
  const transform = new TransformStream({
    async transform(encodedFrame, controller) {
      // Reconstruct the original frame.
      const view = new DataView(encodedFrame.data);

      // Construct a new buffer
      const newData = new ArrayBuffer(encodedFrame.data.byteLength);
      const newView = new DataView(newData);

      // Encrypt frame bytes using the encryptFunction() method (not shown)
      for (let i = 0; i < encodedFrame.data.byteLength; ++i) {
        const encryptedByte = encryptFunction(~view.getInt8(i));
        newView.setInt8(i, encryptedByte);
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedAudioFrame)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedAudioFrame)

## See also

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
- [TransformStream](Web-API-TransformStream--11290d7e0d.md)
- [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md)
- [RTCEncodedVideoFrame](Web-API-RTCEncodedVideoFrame--a89288c1e8.md)
