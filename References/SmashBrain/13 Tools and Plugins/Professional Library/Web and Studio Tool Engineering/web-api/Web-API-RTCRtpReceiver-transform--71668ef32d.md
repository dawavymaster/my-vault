---
title: 'MDN — RTCRtpReceiver: transform property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/transform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 86c55ca7764a5c50b33e921e266ede105a0fd292b06f9c3c4f63a2a73dd94948
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 303
---

# MDN — RTCRtpReceiver: transform property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) · [RTCRtpSender: transform property](Web-API-RTCRtpSender-transform--dd56f1f8e7.md) · [TransformStream](Web-API-TransformStream--11290d7e0d.md) · [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/transform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/transform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/transform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCRtpReceiver.transform`

## Reference text

The **`transform`** property of the [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) object is used to insert a transform stream ([TransformStream](Web-API-TransformStream--11290d7e0d.md)) running in a worker thread into the receiver pipeline.
This allows stream transforms to be applied to encoded video and audio frames as they arrive from the packetizer (before they are played/rendered).

The transform that is to be added is defined using an [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) and its associated [Worker](Web-API-Worker--631c914a06.md).
If the transform is set in the peer connection [`track` event](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event) handler, the transform stream will receive the first full incoming frame for the track.

## Value

A [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md)<!-- or [SFrameTransform](https://developer.mozilla.org/en-US/docs/Web/API/SFrameTransform) -->, or `null` if the receiver has no associated transform stream.

## Example

Note that this is part of a larger example in the guide topic [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md).

## Adding a transform for incoming frames

This example shows how you add a WebRTC encoded transform to modify an incoming stream.
The code assumes that there is an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) called `peerConnection` that is already connected to a remote peer.

To add a transform stream into the pipeline for incoming frames we need to construct an [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) and assign it to the receiver's `transform` property.
We can do this in the [`track` event](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event) handler as shown.
This event is fired on the peer connection whenever the remote end sends a track.
The `event.receiver` property is an [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md).

```js
const worker = new Worker("worker.js");
peerConnection.ontrack = (event) => {
  event.receiver.transform = new RTCRtpScriptTransform(worker, {
    someOption: "receiverTransform",
  });
};
```

Because the transform is constructed immediately after creation of the [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md), it will receive the first incoming frame.
The object passed as the second parameter in the [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) constructor is sent to the worker thread, and can be used by worker code to provide a different transform for the incoming frames than is used for outgoing frames.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/transform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/transform)

## See also

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
- [RTCRtpSender.transform](Web-API-RTCRtpSender-transform--dd56f1f8e7.md)
