---
title: 'MDN — RTCPeerConnection: createAnswer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createAnswer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 166aebc7467476042fe340dc60cbbb13e5b09b9eb38b01d68e162e6eaa7755f0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 513
---

# MDN — RTCPeerConnection: createAnswer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Callback function](../glossary/Glossary-Callback_function--c43664cf90.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: setLocalDescription() method](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) · [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createAnswer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/createanswer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/createanswer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.createAnswer`

## Reference text

The **`createAnswer()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface creates an [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) answer to an offer received from a remote peer during the offer/answer negotiation of a WebRTC connection.

The answer contains information about any media already attached to the session, codecs and options supported by the browser, and any [ICE](../glossary/Glossary-ICE--30f30bdbea.md) candidates already gathered.
The answer is delivered to the returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md), and should then be sent to the source of the offer to continue the negotiation process.

## Syntax

```js-nolint
createAnswer()
createAnswer(options)

createAnswer(successCallback, failureCallback) // deprecated
createAnswer(successCallback, failureCallback, options) // deprecated
```

### Parameters

- `options` *[optional]*
  - : An optional object providing options requested for the answer.
    Currently, there are no available options.

### Deprecated parameters

In older code and documentation, you may see a callback-based version of this function.
This has been deprecated and its use is **strongly** discouraged.
You should update any existing code to use the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based version of `createAnswer()` instead.
The parameters for the older form of `createAnswer()` are described below, to aid in updating existing code.

- `successCallback` *[deprecated]*
  - : A [callback function](../glossary/Glossary-Callback_function--c43664cf90.md) which will be passed a single [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md) object describing the newly-created answer.
- `failureCallback` *[deprecated]*
  - : A [callback function](../glossary/Glossary-Callback_function--c43664cf90.md) which will be passed a single [DOMException](Web-API-DOMException--e2b088cb9e.md) object explaining why the request to create an answer failed.
- `options` *[optional]*
  - : An optional object providing options requested for the answer.

### Exceptions

- `NotReadableError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The identity provider wasn't able to provide an identity assertion.
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Generation of the SDP failed for some reason; this is a general failure catch-all exception.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an object containing the same properties as an [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md) object:

- `type`
  - : A string whose value is `"answer"`.
- `sdp`
  - : A string containing the SDP describing the session, to be delivered to the remote peer.

## Examples

Here is a segment of code taken from the code that goes with the article [Signaling and video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md).
This code comes from the handler for the message sent to carry an offer to another peer across the signaling channel.

> [!NOTE]
> Keep in mind that this is part of the signaling process, the transport layer for which is an implementation detail that's entirely up to you.
> In this case, a [WebSocket](Web-API-WebSockets_API--04504fba31.md) connection is used to send a [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) message with a `type` field with the value "video-answer" to the other peer, carrying the answer to the device which sent the offer to connect.
> The contents of the object being passed to the `sendToServer()` function, along with everything else in the promise fulfillment handler, depend entirely on your design

```js
pc.createAnswer()
  .then((answer) => pc.setLocalDescription(answer))
  .then(() => {
    // Send the answer to the remote peer through the signaling server.
  })
  .catch(handleGetUserMediaError);
```

This asks [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) to create and return a new answer.
In our promise handler, the returned answer is set as the description of the local end of the connection by calling [setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md).

Once that succeeds, the answer is sent to the signaling server using whatever protocol you see fit.

[Promise.catch()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise-catch--bbb1d04e41.md) is used to trap and handle errors.

See [Handling the invitation](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md) in our WebRTC chat example to view the complete code from which this snippet is derived; that will help you understand the signaling process and how answers work.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createAnswer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createAnswer)
