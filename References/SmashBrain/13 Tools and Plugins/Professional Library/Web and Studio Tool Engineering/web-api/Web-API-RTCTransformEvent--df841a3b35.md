---
title: MDN — RTCTransformEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCTransformEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bde3a9807285eee69547584890b1e4a5fde05e0c7d00e4c06a6ecddf1e95b129
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 265
---

# MDN — RTCTransformEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope: rtctransform event](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) · [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) · [TransformStream](Web-API-TransformStream--11290d7e0d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransformEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtctransformevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtctransformevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCTransformEvent`

## Reference text

The **`RTCTransformEvent`** of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) represent an event that is fired in a dedicated worker when an encoded frame has been queued for processing by a [WebRTC Encoded Transform](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md).

The interface has a [transformer](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransformEvent/transformer) property that exposes a readable stream and a writable stream.
A worker should read encoded frames from `transformer.readable`, modify them as needed, and write them to `transformer.writable` in the same order and without any duplication.

At time of writing there is just one event based on `RTCTransformEvent`: [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransformEvent)

## Instance properties

_Since `RTCTransformEvent` is based on [Event](Web-API-Event--dafe6b375e.md), its properties are also available._

- [RTCTransformEvent.transformer](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransformEvent/transformer) *[read-only]*
  - : Returns the [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) associated with the event.

## Transform event types

There is only one type of transform event.

### `rtctransform`

The [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) event is fired at the worker global scope on construction of an associated [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md), and whenever a new encoded video or audio frame is enqueued for processing.

You can add a `rtctransform` event listener to be notified when the new frame is available using either [DedicatedWorkerGlobalScope.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or the `onrtctransform` event handler property.

## Example

This example creates an event listener for the [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) event.

The example assumes we have a [TransformStream](Web-API-TransformStream--11290d7e0d.md) with an `options` object passed from a [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) constructor in the main-thread.
The code at the end shows how the stream is piped through the transform stream from the `readable` to the `writable`.

```js
addEventListener("rtctransform", (event) => {
  let transform;
  // Select a transform based on passed options
  if (event.transformer.options.name === "senderTransform") {
    transform = createSenderTransform(); // A TransformStream (not shown)
  } else if (event.transformer.options.name === "receiverTransform") {
    transform = createReceiverTransform(); // A TransformStream (not shown)
  }
  // Pipe frames from the readable to writeable through TransformStream
  event.transformer.readable
    .pipeThrough(transform)
    .pipeTo(event.transformer.writable);
});
```

Note that this code is part of a more complete example provided in [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransformEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransformEvent)

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
- [TransformStream](Web-API-TransformStream--11290d7e0d.md)
