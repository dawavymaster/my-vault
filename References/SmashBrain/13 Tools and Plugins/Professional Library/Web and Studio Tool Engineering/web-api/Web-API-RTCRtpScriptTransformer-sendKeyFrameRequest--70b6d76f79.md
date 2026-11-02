---
title: 'MDN — RTCRtpScriptTransformer: sendKeyFrameRequest() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/sendKeyFrameRequest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 641068e52df650afcf6a466309167a666c6bb83a0837d838bd4f8cc8a39d2456
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 350
---

# MDN — RTCRtpScriptTransformer: sendKeyFrameRequest() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DedicatedWorkerGlobalScope: rtctransform event](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) · [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/sendKeyFrameRequest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransformer/sendkeyframerequest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransformer/sendkeyframerequest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpScriptTransformer.sendKeyFrameRequest`

## Reference text

The **`sendKeyFrameRequest()`** method of the [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) interface may be called by a [WebRTC Encoded Transform](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md) that is processing incoming encoded video frames, in order to request a key frame from the sender.

The method may only be called when receiving _video_ (not audio) frames and if, for whatever reason, a recipient will not be able to decode the video without a new key frame.
Note that the user agent can decide that the request for a key frame is not necessary, in which case the returned promise will fulfill even though the request was not actually sent.

> [!NOTE]
> It might be called, for example, if a new user joins a WebRTC conference, in order to reduce the time before they receive a key frame and can hence start displaying video.
> For more information see [Triggering a key frame](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md) in Using WebRTC Encoded Transforms.

## Syntax

```js-nolint
sendKeyFrameRequest()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with `undefined` once the request is sent, or the user agent decides that it does not need to.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The de-packetizer is not processing video packets, or is `undefined`.

## Examples

The example below shows how the main thread of a WebRTC application that is receiving encoded video might pass a decryption key to a receiver transform, and request the sender emit a key frame.

Note that the main thread doesn't have direct access to the [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) object, so it needs to pass the key to the worker.
Here we do that with a `MessageChannel`, transferring the second port to the transformer code running in the worker.
The code assumes there is already a peer connection, and `videoReceiver` is an [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md).

```js
const worker = new Worker("worker.js");
const channel = new MessageChannel();

videoReceiver.transform = new RTCRtpScriptTransform(
  worker,
  { name: "receiverTransform", port: channel.port2 },
  [channel.port2],
);

// Post new key to the receiver
channel.port1.start();
channel.port1.postMessage({
  key: "93ae0927a4f8e527f1gce6d10bc6ab6c",
});
```

The [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) event handler in the worker gets the port as `event.transformer.options.port`.
The code snippet below shows how that is used to listen for `message` events on the channel.
If an event is received the handler gets the `key`, and then calls `sendKeyFrameRequest()` on the transformer.

```js
event.transformer.options.port.onmessage = (event) => {
  const { key } = event.data;
  // key is used by the transformer to decrypt frames (not shown)

  // Request sender to emit a key frame.
  // Here 'rcEvent' is the rtctransform event.
  rcEvent.transformer.sendKeyFrameRequest();
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/sendKeyFrameRequest)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/sendKeyFrameRequest)

## See also

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
- [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md)
