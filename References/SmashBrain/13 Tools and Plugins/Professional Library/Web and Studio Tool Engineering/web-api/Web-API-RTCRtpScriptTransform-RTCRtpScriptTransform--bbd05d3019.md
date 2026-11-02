---
title: 'MDN — RTCRtpScriptTransform: RTCRtpScriptTransform() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransform/RTCRtpScriptTransform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7991706c6ef998ba3d5e70731dd0c4210a1494420e9b5673704bfb00dc652e56
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 346
---

# MDN — RTCRtpScriptTransform: RTCRtpScriptTransform() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DedicatedWorkerGlobalScope: rtctransform event](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [RTCRtpReceiver: transform property](Web-API-RTCRtpReceiver-transform--71668ef32d.md) · [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) · [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransform/RTCRtpScriptTransform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransform/rtcrtpscripttransform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransform/rtcrtpscripttransform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.RTCRtpScriptTransform.RTCRtpScriptTransform`

## Reference text

The **`RTCRtpScriptTransform()`** constructor creates a new [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) object.

Constructing the `RTCRtpScriptTransform` creates a counterpart [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) in the specified worker, along with passed options (if any). Objects in the third parameter to the constructor are transferred.

The [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) event is then fired at the worker global object.
Worker code can use the `event.transformer` property to get the counterpart [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md), and `event.transformer.options` is used to get the options.

Note that the options are primarily used to inform the worker whether the transformer is processing incoming or outgoing frames, so that it can apply an appropriate transform.

## Syntax

```js-nolint
new RTCRtpScriptTransform(worker)
new RTCRtpScriptTransform(worker, options)
new RTCRtpScriptTransform(worker, options, transfer)
```

### Parameters

- `worker`
  - : A [Worker](Web-API-Worker--631c914a06.md), which will define code for one or more WebRTC transform streams.
- `options` *[optional]*
  - : An arbitrary object that will be made available in the worker.
    This is most commonly used to inform the worker whether it injected into the WebRTC sender or receiver pipeline, and hence which transform should be applied.
    However it may also be used to send any other object, such as a [MessagePort](Web-API-MessagePort--5fbb540541.md) for communicating dynamically with the transformer.
- `transfer` *[optional]*
  - : An optional [array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) that will be transferred to the worker.
    After transfer, these objects are unusable in the main thread.

### Exceptions

- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if an object in `transfer` cannot be transferred.

## Examples

The first example below shows construction of a [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) that is then assigned to a [RTCRtpSender.transform](Web-API-RTCRtpSender-transform--dd56f1f8e7.md).
The constructor takes an optional object with the property `name` and `senderTransform`.
The worker can use this option to understand when it is transforming encoded frames from the encoder (rather than incoming frames from the packetizer).

```js
// Create a worker containing a TransformStream
const worker = new Worker("worker.js");
videoSender.transform = new RTCRtpScriptTransform(worker, {
  name: "senderTransform",
});
```

Any property name and value can be used in the options, as long as they can be serialized (and [transferred](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) if specified in the last constructor parameter).
The code below transfers the second port of a [MessageChannel](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel) to the worker, which we might do in order to dynamically update transform code with (say) a new encryption key.

```js
// Create a worker containing a TransformStream
const worker = new Worker("worker.js");
const channel = new MessageChannel();

const transform = new RTCRtpScriptTransform(
  worker,
  { purpose: "encrypt", port: channel.port2 },
  [channel.port2],
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransform/RTCRtpScriptTransform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransform/RTCRtpScriptTransform)

## See also

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
- [RTCRtpSender.transform](Web-API-RTCRtpSender-transform--dd56f1f8e7.md)
- [RTCRtpReceiver.transform](Web-API-RTCRtpReceiver-transform--71668ef32d.md)
