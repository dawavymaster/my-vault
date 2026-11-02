---
title: MDN — RTCRtpScriptTransform
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4f469553d7e111be8661f0e008f628a694fb71ba05dd1fcc5dadb856c77e305c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 670
---

# MDN — RTCRtpScriptTransform

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope: rtctransform event](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: addTrack() method](Web-API-RTCPeerConnection-addTrack--e62c53e13c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCRtpScriptTransform`

## Reference text

The **`RTCRtpScriptTransform`** interface of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) is used to insert a [WebRTC Encoded Transform](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md) (a [TransformStream](Web-API-TransformStream--11290d7e0d.md) running in a worker thread) into the WebRTC sender and receiver pipelines.

## Constructor

- [RTCRtpScriptTransform()](Web-API-RTCRtpScriptTransform-RTCRtpScriptTransform--bbd05d3019.md)
  - : Creates a new instance of the `RTCRtpScriptTransform` object.

## Instance properties

None.

## Instance methods

None.

## Description

**`RTCRtpScriptTransform`** instances are constructed with a [Worker](Web-API-Worker--631c914a06.md), in which the transform stream code will run, along with an (optional) `options` object and array of [transferrable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) that will be passed to the worker.
They are then added into incoming and outgoing RTC pipelines by assigning them to [RTCRtpReceiver.transform](Web-API-RTCRtpReceiver-transform--71668ef32d.md) and [RTCRtpSender.transform](Web-API-RTCRtpSender-transform--dd56f1f8e7.md), respectively.

On construction of this object, and whenever an encoded frame arrives, the [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) event is fired on the worker global object.
The event's `transformer` property is a [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md), the worker-side counterpart to the main-thread `RTCRtpScriptTransform`.
This has `readable` ([ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)) and `writable` ([WritableStream](Web-API-WritableStream--fdacad6a88.md)) properties that have been shared from the main thread `RTCRtpScriptTransform` — where they are not public.
If the corresponding `RTCRtpScriptTransform` is used with an `RTCRtpReceiver`, then the `readable` queues incoming encoded audio or video frames from the packetizer.
If it is used with `RTCRtpSender` then `readable` contains frames coming from a codec.

The worker thread [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) event handler defines a [pipe chain](Web-API-Streams_API-Concepts--1cad36b13f.md).
This pipes encoded frames from `event.transformer.readable`, through a [TransformStream](Web-API-TransformStream--11290d7e0d.md) which defines the transformation function, through to `event.transformer.writable`.
The `event.transformer` also has the `options` object passed from the `RTCRtpScriptTransform` constructor (if defined) that can be used to determine the source of the event, and hence the specific [TransformStream](Web-API-TransformStream--11290d7e0d.md) to add to the chain.

## Examples

Note that these examples show how `RTCRtpScriptTransform` is defined and used.
Worker thread transform code is covered as part of the more complete example in [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md).

### Adding a transform for outgoing frames

This example shows how you might stream video from a user's webcam over WebRTC, adding a WebRTC encoded transform to modify the outgoing streams.
The code assumes that there is an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) called `peerConnection` that is already connected to a remote peer.

First we gets a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md), using [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) to get a video [MediaStream](Web-API-MediaStream--61019d13ad.md) from a media device, and then the [MediaStream.getTracks()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/getTracks) method to get the first [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) in the stream.

The track is added to the peer connection using [addTrack()](Web-API-RTCPeerConnection-addTrack--e62c53e13c.md) and sent.
The `addTrack()` method returns the [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) that is being used to send the track.

```js
// Get Video stream and MediaTrack
const stream = await navigator.mediaDevices.getUserMedia({ video: true });
const [track] = stream.getTracks();
const videoSender = peerConnection.addTrack(track, stream);
```

An `RTCRtpScriptTransform` is then constructed taking a worker script, which defines the transform, and an optional object that can be used to pass arbitrary messages to the worker (in this case we've used a `name` property with value "senderTransform" to tell the worker that this transform will be added to the outbound stream).
We then add the transform to the sender by assigning it to the [RTCRtpSender.transform](Web-API-RTCRtpSender-transform--dd56f1f8e7.md) property.

```js
// Create a worker containing a TransformStream
const worker = new Worker("worker.js");
videoSender.transform = new RTCRtpScriptTransform(worker, {
  name: "senderTransform",
});
```

Note that you can add the transform at any time.
However by adding it immediately after calling `addTrack()` the transform will get the first encoded frame that is sent.

### Adding a transform for incoming frames

This example shows how you add a WebRTC encoded transform to modify an incoming stream.
The code assumes that there is an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) called `peerConnection` that is already connected to a remote peer.

First we add an `RTCPeerConnection` [`track` event](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event) handler to catch the event when a new track is streamed.
Within the handler we construct an `RTCRtpScriptTransform` and add it to `event.receiver.transform` (`event.receiver` is a [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)).
As in the previous example, the constructor takes an object with `name` property: but here we use `receiverTransform` as the value to tell the worker that frames are incoming from the packetizer.

```js
peerConnection.ontrack = (event) => {
  const worker = new Worker("worker.js");
  event.receiver.transform = new RTCRtpScriptTransform(worker, {
    name: "receiverTransform",
  });
  receivedVideo.srcObject = event.streams[0];
};
```

Note again that you can add the transform stream at any time.
However by adding it in the `track` event handler ensures that the transform stream will get the first encoded frame for the track.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransform)

## See also

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
- [TransformStream](Web-API-TransformStream--11290d7e0d.md)
- [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md)
