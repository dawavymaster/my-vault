---
title: 'MDN — RTCRtpScriptTransformer: generateKeyFrame() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/generateKeyFrame
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 42a9ad9e8fdbde1ca151ebbd012a095676699289e2e991753e930a19656c7ada
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 594
---

# MDN — RTCRtpScriptTransformer: generateKeyFrame() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DedicatedWorkerGlobalScope: rtctransform event](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) · [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) · [RTCRtpScriptTransformer: sendKeyFrameRequest() method](Web-API-RTCRtpScriptTransformer-sendKeyFrameRequest--70b6d76f79.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) · [RTCRtpSender: getParameters() method](Web-API-RTCRtpSender-getParameters--01de4e3762.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/generateKeyFrame) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransformer/generatekeyframe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransformer/generatekeyframe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpScriptTransformer.generateKeyFrame`

## Reference text

The **`generateKeyFrame()`** method of the [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) interface causes a video encoder to generate a key frame.

## Syntax

```js-nolint
generateKeyFrame()
generateKeyFrame(rid)
```

### Parameters

- `rid` *[optional]*
  - : A string containing the "restriction identifier" ("RID") of the stream/encoder that must generate the new key frame.

    The value must have between 1 and 255 characters (inclusive), and contain only the alphanumeric characters, underscore, and hyphen (`A-Z`, `a-z`, `0-9`, `-`, `_`).
    RIDs are case sensitive and must be unique for the peer communication channel.
    <!-- RFC8851 allows '-' and '_' and unlimited length. RFC 8852 disagrees (https://www.rfc-editor.org/errata/eid7132) -->

    The first encoder that matches the specified `rid` is used.
    If no encoder matches the `rid` then the first encoder is used, and `rid` is set to the encoder's restrictions.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with the timestamp of the frame, or rejects with an exception value.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The encoder is not processing video frames, or is `undefined`.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The provided `rid` but does not conform to the grammar requirements.
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : There are no video encoders. This might be raised if the corresponding `RTCRtpSender` is not active or its track is ended.

## Description

This method can be called by a transformer that is processing outgoing encoded video frames to force a new complete (key) frame to be sent.
It might be needed by a [WebRTC Encoded Transform](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md) that encrypts frames, to ensure that if a new encryption key is added, a key frame encrypted with that key is sent as soon as possible.

The sender can specify a RID (also referred to as a "restriction identifier" or "RTP stream ID") to control what codec generates the new key frame.
A stream might contain (simulcast) multiple versions of the same source, each with different properties such as resolution and frame rate.
The RID is used to indicate a specific RTP stream, and hence the encoder that needs to generate a new frame.
Note that the available RID values are set when the transceiver used by the connection is created.
The RID values being used can be queried by calling [RTCRtpSender.getParameters()](Web-API-RTCRtpSender-getParameters--01de4e3762.md) and inspecting the [`encodings`](Web-API-RTCRtpSender-getParameters--01de4e3762.md) property of the returned value.

The promise returned by the method will resolve just before enqueuing the corresponding key frame in a `RTCRtpScriptTransformer` readable.

> [!NOTE]
> Sending multiple streams (RID) at a time is called "simulcast".
> This feature provides a [middlebox](https://en.wikipedia.org/wiki/Middlebox) with the same stream in multiple levels of video quality, allowing it to manage bandwidth by selectively transmitting appropriate levels to participants and switch resolution rapidly on the fly (i.e., switching to forward low-quality video for everyone except the active speaker).
> The recipient only ever gets one stream, which is why the comparable receiver method [RTCRtpScriptTransformer.sendKeyFrameRequest()](Web-API-RTCRtpScriptTransformer-sendKeyFrameRequest--70b6d76f79.md) does not require that an RID is specified.

## Examples

### Sending a key frame

The example below shows how the main thread might pass an encryption key to a sender transform, and trigger the codec to generate a key frame.

Note that the main thread doesn't have direct access to the [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) object, so it needs to pass the key and RID to the worker.
Here we do that with a `MessageChannel`, transferring the second port to the transformer code running in the worker.
The code assumes there is already a peer connection, and `videoSender` is an [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md).

```js
const worker = new Worker("worker.js");
const channel = new MessageChannel();

videoSender.transform = new RTCRtpScriptTransform(
  worker,
  { name: "senderTransform", port: channel.port2 },
  [channel.port2],
);

// Post RID and new key to the sender
channel.port1.start();
channel.port1.postMessage({
  rid: "1",
  key: "93ae0927a4f8e527f1gce6d10bc6ab6c",
});
```

The [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) event handler in the worker gets the port and uses it to listen for `message` events.
If an event is received it gets the `rid` and `key`, and then calls `generateKeyFrame()`.

```js
event.transformer.options.port.onmessage = (event) => {
  const { rid, key } = event.data;
  // key is used by the transformer to encrypt frames (not shown)

  // Get codec to generate a new key frame using the rid
  // Here 'rcEvent' is the rtctransform event.
  rcEvent.transformer.generateKeyFrame(rid);
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/generateKeyFrame)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/generateKeyFrame)

## See also

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
