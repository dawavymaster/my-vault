---
title: 'MDN — RTCEncodedVideoFrame: getMetadata() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame/getMetadata
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 47be9125415eaa3593aa8a7bce807635ff027ff9c6c7724d9aa301f0a10fb75c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 547
---

# MDN — RTCEncodedVideoFrame: getMetadata() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Performance: timeOrigin property](Web-API-Performance-timeOrigin--5950c71a45.md) · [RTCEncodedVideoFrame](Web-API-RTCEncodedVideoFrame--a89288c1e8.md) · [RTCInboundRtpStreamStats: ssrc property](Web-API-RTCInboundRtpStreamStats-ssrc--638721c960.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame/getMetadata) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcencodedvideoframe/getmetadata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcencodedvideoframe/getmetadata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCEncodedVideoFrame.getMetadata`

## Reference text

*[worker availability: see upstream page]*

The **`getMetadata()`** method of the [RTCEncodedVideoFrame](Web-API-RTCEncodedVideoFrame--a89288c1e8.md) interface returns an object containing the metadata associated with the frame.

This includes information about the frame, such as its size, video encoding, other frames needed to construct a full image, timestamp, and other information.

## Syntax

```js-nolint
getMetadata()
```

### Parameters

None.

### Return value

An object with the following properties:

- `contributingSources`
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of sources (ssrc) that have contributed to the frame.
    Consider the case of a conferencing application that combines the audio and video from multiple users.
    The `synchronizationSource` would include the ssrc of the application, while `contributingSources` would include the ssrc values of all the individual video and audio sources.
- `dependencies`
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of positive integers indicating the frameIds of frames on which this frame depends.
    For a key frame this will be empty, as a key frame contains all the information it needs to construct the image.
    For a delta frame this will list all the frames needed to render this frame.
    The type of frame can be determined using [RTCEncodedVideoFrame.type](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame/type).
- `frameId`
  - : A positive integer value indicating the id of this frame.
- `height`
  - : A positive integer indicating the height of the frame.
    The maximum value is 65535.
- `mimeType`
  - : A string containing the [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) of the codec used, such as "video/VP8".
- `payloadType`
  - : A positive integer value in the range from 0 to 127 that describes the format of the RTP payload.
    The mappings of values to formats is defined in RFC3550.
- `receiveTime`
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the timestamp of the last received packet of an incoming frame (from an [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)) used to produce this media frame, relative to [Performance.timeOrigin](Web-API-Performance-timeOrigin--5950c71a45.md).
- `rtpTimestamp`
  - : A positive integer that reflects the sampling instant of the first octet in the RTP data packet (see [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html)).
- `spatialIndex`
  - : A positive integer indicating the spatial index of the frame.
    Some codecs allow generation of layers of frames with different layers of resolutions.
    Frames in higher layers can be selectively dropped in order to reduce bit rate when needed, while maintaining acceptable video quality.
- `synchronizationSource`
  - : A positive integer value indicating synchronization source ("ssrc") of the stream of RTP packets that are described by this encoded video frame.
    A source might be something like a camera or microphone, or some kind of mixer app that combines multiple sources.
    All packets from the same source share the same time source and sequence space, and so can be ordered relative to each other.
    Note two frames with the same value refer to the same source (for more information see [`RTCInboundRtpStreamStats.ssrc`](Web-API-RTCInboundRtpStreamStats-ssrc--638721c960.md)).
- `temporalIndex`
  - : A positive integer indicating the temporal index of the frame.
    Some codecs group frames in layers, based on whether dropping a frame will prevent others from being decoded.
    Frames in higher layers can be selectively dropped in order to reduce bit rate when needed, while maintaining acceptable video quality.
- `width`
  - : A positive integer indicating the width of the frame.
    The maximum value is 65535.

## Examples

This example [WebRTC encoded transform](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md) implementation shows how you might get the frame metadata in a `transform()` function and log it.

```js
addEventListener("rtctransform", (event) => {
  const transform = new TransformStream({
    async transform(encodedFrame, controller) {
      // Get the metadata and log
      const frameMetaData = encodedFrame.getMetadata();
      console.log(frameMetaData);

      // Enqueue the frame without modifying
      controller.enqueue(encodedFrame);
    },
  });
  event.transformer.readable
    .pipeThrough(transform)
    .pipeTo(event.transformer.writable);
});
```

The resulting object from a local webcam might look like the one shown below.
Note that there are no contributing sources because there is just one source.

```json
{
  "contributingSources": [],
  "mimeType": "video/VP8",
  "payloadType": 96,
  "rtpTimestamp": 2503280194,
  "synchronizationSource": 1736709460,
  "dependencies": [],
  "frameId": 1,
  "height": 240,
  "spatialIndex": 0,
  "temporalIndex": 0,
  "width": 320
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame/getMetadata)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedVideoFrame/getMetadata)

## See also

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
