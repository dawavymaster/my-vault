---
title: 'MDN — RTCRtpScriptTransformer: readable property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/readable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 664e3662c50bbb9c7f168e0839d740a13bc76de2c63d05565b3d9cc7155b390d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 222
---

# MDN — RTCRtpScriptTransformer: readable property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope: rtctransform event](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) · [RTCEncodedAudioFrame](Web-API-RTCEncodedAudioFrame--7062473c3b.md) · [RTCEncodedVideoFrame](Web-API-RTCEncodedVideoFrame--a89288c1e8.md) · [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) · [RTCRtpScriptTransform: RTCRtpScriptTransform() constructor](Web-API-RTCRtpScriptTransform-RTCRtpScriptTransform--bbd05d3019.md) · [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/readable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransformer/readable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransformer/readable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCRtpScriptTransformer.readable`

## Reference text

The **`readable`** read-only property of the [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) interface returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) instance is a source for encoded media frames.

When the corresponding [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) is inserted into the WebRTC sender and receiver pipelines, this stream may be enqueued with outgoing or incoming encoded media frames ([RTCEncodedVideoFrame](Web-API-RTCEncodedVideoFrame--a89288c1e8.md) or [RTCEncodedAudioFrame](Web-API-RTCEncodedAudioFrame--7062473c3b.md)).
A WebRTC encoded transform can read the frames, modify them as needed, and then send them back into the WebRTC pipeline by writing them to [RTCRtpScriptTransformer.writable](Web-API-RTCRtpScriptTransformer-writable--889a25b228.md).
A common way to perform this operation is to pipe the frames through a [TransformStream](Web-API-TransformStream--11290d7e0d.md).

## Value

A [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md).

## Examples

The following example shows how `readable` is piped through a [TransformStream](Web-API-TransformStream--11290d7e0d.md) to [RTCRtpScriptTransformer.writable](Web-API-RTCRtpScriptTransformer-writable--889a25b228.md).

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
`event.transformer` is the [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) that has a `readable` and `writable` property.

A different [TransformStream](Web-API-TransformStream--11290d7e0d.md) is created to process outgoing and incoming frames, using `createSenderTransform()` or `createReceiverTransform()`, respectively (implementations not shown).
The event handler chooses the correct transform stream to use based on options passed through from the [`RTCRtpScriptTransform` constructor](Web-API-RTCRtpScriptTransform-RTCRtpScriptTransform--bbd05d3019.md) and assigns it to `transform`.

The code calls [ReadableStream.pipeThrough()](Web-API-ReadableStream-pipeThrough--9a7947e485.md) on the `readable` to pipe encoded frames through the selected `TransformStream`, and then [ReadableStream.pipeTo()](Web-API-ReadableStream-pipeTo--9988fbe21e.md) to pipe them to the [RTCRtpScriptTransformer.writable](Web-API-RTCRtpScriptTransformer-writable--889a25b228.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/readable)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/readable)

## See also

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
