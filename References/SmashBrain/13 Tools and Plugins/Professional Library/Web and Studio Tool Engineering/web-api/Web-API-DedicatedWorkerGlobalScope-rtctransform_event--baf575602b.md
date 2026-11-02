---
title: 'MDN — DedicatedWorkerGlobalScope: rtctransform event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/rtctransform_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3398537a842f532603607ca32bbe687e31ced65a8e3b4b2d6b9b967382b0a66b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — DedicatedWorkerGlobalScope: rtctransform event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) · [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) · [RTCTransformEvent](Web-API-RTCTransformEvent--df841a3b35.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/rtctransform_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dedicatedworkerglobalscope/rtctransform_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dedicatedworkerglobalscope/rtctransform_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.DedicatedWorkerGlobalScope.rtctransform_event`

## Reference text

*[worker availability: see upstream page]*

The **`rtctransform`** event is fired at a worker's [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) object when an encoded video or audio frame has been queued for processing by a [WebRTC Encoded Transform](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC%20API/Using%20Encoded%20Transforms).

The event's [transformer](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransformEvent/transformer) property returns a [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) that exposes the [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) on which the frame is queued, and a [WritableStream](Web-API-WritableStream--fdacad6a88.md) where the frame can be written to inject it back into the WebRTC pipeline.

This event is not cancellable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("rtctransform", (event) => { })

onrtctransform = (event) => { }
```

## Event type

A [RTCTransformEvent](Web-API-RTCTransformEvent--df841a3b35.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/rtctransform_event)

## Example

The following code snippet shows a handler for the `rtctransform` event in the worker, added to the global scope using `addEventListener()`.
The `event.transformer` is a [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md), the worker side counterpart to [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md).

```js
addEventListener("rtctransform", (event) => {
  let transform;
  // Select a transform based on passed options
  if (event.transformer.options.name === "senderTransform")
    transform = createSenderTransform(); // A TransformStream
  else if (event.transformer.options.name === "receiverTransform")
    transform = createReceiverTransform(); // A TransformStream
  else return;

  // Pipe frames from the readable to writeable through TransformStream
  event.transformer.readable
    .pipeThrough(transform)
    .pipeTo(event.transformer.writable);
});
```

The `rtctransform` event is fired when an encoded frame is enqueued on the [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) and just once when the transformer's corresponding [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) is constructed.
The code first determines what transform to apply using `name` value passed in the options (this allows [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) instances added to the incoming and outgoing WebRTC pipelines to share a single worker).
Encoded frames are then piped from the readable, through the selected transform [TransformStream](Web-API-TransformStream--11290d7e0d.md), to a writeable.
The actual transforming code is not shown.

Note that this code is part of a more complete example provided in [Using WebRTC Encoded Transforms](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC%20API/Using%20Encoded%20Transforms).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/rtctransform_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/rtctransform_event)

## See also

- [Using WebRTC Encoded Transforms](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC%20API/Using%20Encoded%20Transforms)
