---
title: MDN — RTCRtpScriptTransformer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cf38c0f6010a26dbacbc0966022a6d789af5853028399957c3ba112cf926dbfe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 847
---

# MDN — RTCRtpScriptTransformer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope: rtctransform event](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) · [RTCEncodedAudioFrame](Web-API-RTCEncodedAudioFrame--7062473c3b.md) · [RTCEncodedVideoFrame](Web-API-RTCEncodedVideoFrame--a89288c1e8.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) · [RTCRtpScriptTransform: RTCRtpScriptTransform() constructor](Web-API-RTCRtpScriptTransform-RTCRtpScriptTransform--bbd05d3019.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransformer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransformer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCRtpScriptTransformer`

## Reference text

The **`RTCRtpScriptTransformer`** interface of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) provides a worker-side [Stream API](Web-API-Streams_API--78e05f2d60.md) interface that a [WebRTC Encoded Transform](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md) can use to modify encoded media frames in the incoming and outgoing WebRTC pipelines.

> [!NOTE]
> This feature is available in [_Dedicated_ Web Workers](Web-API-Web_Workers_API--375311b38e.md).

## Instance properties

- [RTCRtpScriptTransformer.readable](Web-API-RTCRtpScriptTransformer-readable--5da26f1dd3.md) *[read-only]*
  - : A [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) on which encoded frames from the WebRTC sender or receiver pipelines may be enqueued.
- [RTCRtpScriptTransformer.writable](Web-API-RTCRtpScriptTransformer-writable--889a25b228.md) *[read-only]*
  - : A [WritableStream](Web-API-WritableStream--fdacad6a88.md) that encoded frames should be piped to.
- [RTCRtpScriptTransformer.options](Web-API-RTCRtpScriptTransformer-options--c334afab6b.md) *[read-only]*
  - : Options passed from the [`RTCRtpScriptTransform` constructor](Web-API-RTCRtpScriptTransform-RTCRtpScriptTransform--bbd05d3019.md), which are used to configure transform code based on whether incoming or outgoing frames are being processed.

## Instance methods

- [RTCRtpScriptTransformer.generateKeyFrame()](Web-API-RTCRtpScriptTransformer-generateKeyFrame--3163511eec.md)
  - : Requests a video encoder generate a key frame. May be called by a transformer in the sender pipeline when processing outgoing frames.
- [RTCRtpScriptTransformer.sendKeyFrameRequest()](Web-API-RTCRtpScriptTransformer-sendKeyFrameRequest--70b6d76f79.md)
  - : Requests the sender send a key frame. May be called by a transformer in the receiver pipeline when processing incoming encoded video frames.

## Description

A `RTCRtpScriptTransformer` instance is created as part of construction of an associated [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md), which specifies the worker in which the transformer is created and options that will be passed to it.

The transformer is made available to a worker through the [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) event `transformer` property.
This event is fired on construction of the associated [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) and when an encoded frame is enqueued on the [RTCRtpScriptTransformer.readable](Web-API-RTCRtpScriptTransformer-readable--5da26f1dd3.md) from a codec (outgoing) or from the packetizer (incoming).

The transformer exposes a [readable](Web-API-RTCRtpScriptTransformer-readable--5da26f1dd3.md) and [writable](Web-API-RTCRtpScriptTransformer-writable--889a25b228.md) stream into the worker, along with an [options](Web-API-RTCRtpScriptTransformer-options--c334afab6b.md) object provided to the [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) on construction.
When the associated `RTCRtpScriptTransform` is assigned to a [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) or [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md), encoded media frames from the WebRTC sender or receiver pipelines are enqueued on the `readable` stream.

A WebRTC Encoded Transform must read encoded frames from `transformer.readable`, modify them as needed, and write them to `transformer.writable` in the same order, and without any duplication.
The [transformer.options](Web-API-RTCRtpScriptTransformer-options--c334afab6b.md) allow an appropriate transform function to be used, based on whether the encoded media frames are incoming or outgoing.
The transform is usually implemented by piping frames from the `readable` through one or more [TransformStream](Web-API-TransformStream--11290d7e0d.md) instances to the `writable`, transforming them as needed.

The interface also provides methods for a sender to generate get a video encoder to generate a new keyframe, or for a receiver to request a new key frame from the sender's encoder (video encoders commonly send a key frame containing the full information needed to construct an image, and subsequently send delta frames containing just the information that has changed since the previous frame).

These methods are required in cases where a recipient would be unable to decode incoming frames until they receive a new key frame.
For example, a new recipient joining a conference call will not be able see video until they have received a new key frame, since delta frames can only be decoded if you have the last key frame and all subsequent delta frames.
Similarly, if frames are encrypted for a recipient, they will only be able to decode frames once they have received their first encrypted key frame.

## Examples

This example shows the code for a WebRTC Encoded Transform running in a worker.

The code uses `addEventListener()` to register a handler function for the [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) event, which makes the **`RTCRtpScriptTransformer`** available as `event.transformer`.

The handler creates a [TransformStream](Web-API-TransformStream--11290d7e0d.md) and pipes frames from the `event.transformer.readable` through it to `event.transformer.writable`.
The transform stream `transform()` implementation is called for each encoded frame queued on the stream: it can read the data from the frame and in this case negates the bytes and then enqueues the modifiable frame on the stream.

```js
addEventListener("rtctransform", (event) => {
  const transform = new TransformStream({
    start() {}, // Called on startup.
    flush() {}, // Called when the stream is about to be closed.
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

The only special things to note about the [TransformStream](Web-API-TransformStream--11290d7e0d.md) above are that it queues encoded media frames ([RTCEncodedVideoFrame](Web-API-RTCEncodedVideoFrame--a89288c1e8.md) or [RTCEncodedAudioFrame](Web-API-RTCEncodedAudioFrame--7062473c3b.md)) rather than arbitrary "chunks", and that `writableStrategy` and `readableStrategy` properties are not defined (because the queuing strategy is entirely managed by the user agent).

A transform can run in either the incoming or outgoing WebRTC pipelines.
This doesn't matter in the code above, because the same algorithm might be used in the sender to negate the frames, and in the receiver to revert them.
If the sender and receiver pipelines need to apply a different transform algorithm then information about the current pipeline must be passed from the main thread.
This is done by setting an `options` argument in the corresponding [`RTCRtpScriptTransform` constructor](Web-API-RTCRtpScriptTransform-RTCRtpScriptTransform--bbd05d3019.md), which is then made available to the worker in [RTCRtpScriptTransformer.options](Web-API-RTCRtpScriptTransformer-options--c334afab6b.md).

Below we use the `transformer.options` to choose either a sender transform or a receiver transform.
Note that the properties of the object are arbitrary (provided the values can be serialized) and it is also possible to transfer a [MessageChannel](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel) and use it to [communicate with a transform at runtime](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md) in order to, for example, share encryption keys.

```js
// Code to instantiate transform and attach them to sender/receiver pipelines.
onrtctransform = (event) => {
  let transform;
  if (event.transformer.options.name === "senderTransform")
    transform = createSenderTransform();
  // returns a TransformStream (not shown)
  else if (event.transformer.options.name === "receiverTransform")
    transform = createReceiverTransform();
  // returns a TransformStream (not shown)
  else return;
  event.transformer.readable
    .pipeThrough(transform)
    .pipeTo(event.transformer.writable);
};
```

Note that the above code is part of more complete examples provided in [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer)

## See also

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
- [TransformStream](Web-API-TransformStream--11290d7e0d.md)
