---
title: 'MDN — RTCRtpScriptTransformer: writable property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/writable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0c2a184f129a200ec62ef7f60430abcfe71ca178131433424a23760539068590
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — RTCRtpScriptTransformer: writable property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope: rtctransform event](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) · [RTCEncodedAudioFrame](Web-API-RTCEncodedAudioFrame--7062473c3b.md) · [RTCEncodedVideoFrame](Web-API-RTCEncodedVideoFrame--a89288c1e8.md) · [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) · [RTCRtpScriptTransform: RTCRtpScriptTransform() constructor](Web-API-RTCRtpScriptTransform-RTCRtpScriptTransform--bbd05d3019.md) · [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/writable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransformer/writable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransformer/writable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCRtpScriptTransformer.writable`

## Reference text

The **`writable`** read-only property of the [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) interface returns a [WritableStream](Web-API-WritableStream--fdacad6a88.md) instance that can be used as a sink for encoded media frames enqueued on the corresponding [RTCRtpScriptTransformer.readable](Web-API-RTCRtpScriptTransformer-readable--5da26f1dd3.md).

When the corresponding [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) is inserted into the WebRTC sender and receiver pipelines, encoded media frames ([RTCEncodedVideoFrame](Web-API-RTCEncodedVideoFrame--a89288c1e8.md) or [RTCEncodedAudioFrame](Web-API-RTCEncodedAudioFrame--7062473c3b.md)) may be enqueued on the [RTCRtpScriptTransformer.readable](Web-API-RTCRtpScriptTransformer-readable--5da26f1dd3.md).
A WebRTC encoded transform can read the frames from `readable`, modify them as needed, and then send them back into the WebRTC pipeline by sending them to this `writable`.
A common way to perform this operation is to pipe the frames through a [TransformStream](Web-API-TransformStream--11290d7e0d.md).

## Value

A [WritableStream](Web-API-WritableStream--fdacad6a88.md).

## Examples

The following example shows how [RTCRtpScriptTransformer.readable](Web-API-RTCRtpScriptTransformer-readable--5da26f1dd3.md) is piped through a [TransformStream](Web-API-TransformStream--11290d7e0d.md) to `RTCRtpScriptTransformer.writable`.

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

The code implements a handler for the [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) event, which is fired at the global worker object on construction of the corresponding [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md), and when new frames are enqueued for processing.
`event.transformer` is the [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) that has the `writable` and `readable` properties.

A different [TransformStream](Web-API-TransformStream--11290d7e0d.md) is created to process outgoing and incoming frames, using `createSenderTransform()` or `createReceiverTransform()`, respectively (implementations not shown).
The event handler chooses the correct transform stream to use based on options passed through from the [`RTCRtpScriptTransform` constructor](Web-API-RTCRtpScriptTransform-RTCRtpScriptTransform--bbd05d3019.md) and assigns it to `transform`.

The code calls [ReadableStream.pipeThrough()](Web-API-ReadableStream-pipeThrough--9a7947e485.md) on the `readable` to pipe encoded frames through the selected `TransformStream`, and then [ReadableStream.pipeTo()](Web-API-ReadableStream-pipeTo--9988fbe21e.md) to pipe them to the `RTCRtpScriptTransformer.writable`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/writable)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/writable)
