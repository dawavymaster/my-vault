---
title: 'MDN — RTCPeerConnection: createOffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createOffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9b91a8c2e2ee16ab6b2a40a57d9a551e4a180ce7560822d10655e997b01bfd9f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 797
---

# MDN — RTCPeerConnection: createOffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Callback function](../glossary/Glossary-Callback_function--c43664cf90.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createOffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/createoffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/createoffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.createOffer`

## Reference text

The **`createOffer()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface initiates the creation of an [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) offer for the purpose of starting a new WebRTC connection to a remote peer.

The SDP offer includes information about any [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) objects already attached to the WebRTC session, codec, and options supported by the browser, and any candidates already gathered by the [ICE](../glossary/Glossary-ICE--30f30bdbea.md) agent, for the purpose of being sent over the signaling channel to a potential peer to request a connection or to update the configuration of an existing connection.

Add tracks and create data channels before calling `createOffer()`. The offer describes the connection as it is when `createOffer()` is called, so any changes made afterwards are not included in the negotiation (the [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event is fired if you make changes that requires a new offer).

You can avoid the renegotiation triggered by creating a data channel after your first `createOffer()` call by setting `alwaysNegotiateDataChannels` to `true` in the [RTCPeerConnection()](Web-API-RTCPeerConnection-RTCPeerConnection--60200b9f8d.md) constructor. This specifies that the application negotiates data channels in the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) offer before creating an [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md).

## Syntax

```js-nolint
createOffer()
createOffer(options)

createOffer(successCallback, failureCallback) // deprecated
createOffer(successCallback, failureCallback, options) // deprecated
```

### Parameters

- `options` *[optional]*
  - : An object providing the following options requested for the offer:
    - `iceRestart` *[optional]*
      - : To restart ICE on an active connection, set this to `true`.
        This will cause the returned offer to have different credentials than those already in place.
        If you then apply the returned offer, ICE will restart.
        Specify `false` to keep the same credentials and therefore not restart ICE.
        **The default is `false`**. Instead of using this option, consider calling [RTCPeerConnection.restartIce()](Web-API-RTCPeerConnection-restartIce--c200efe10d.md), which will automatically set this flag the next time `createOffer()` is called.
    - `offerToReceiveAudio` *[optional]* *[deprecated]*
      - : Provides additional control over the directionality of audio. For example, it can be used to ensure that audio can be received, regardless if audio is sent or not.
    - `offerToReceiveVideo` *[optional]* *[deprecated]*
      - : Provides additional control over the directionality of video. For example, it can be used to ensure that video can be received, regardless if video is sent or not.

### Deprecated parameters

In older code and documentation, you may see a callback-based version of this function.
This has been deprecated and its use is **strongly** discouraged.
You should update any existing code to use the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based version of `createOffer()` instead.
The parameters for the older form of `createOffer()` are described below, to aid in updating existing code.

- `successCallback` *[deprecated]*
  - : A [callback function](../glossary/Glossary-Callback_function--c43664cf90.md) which will be passed a single [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md) object describing the newly-created offer.
- `errorCallback` *[deprecated]*
  - : A [callback function](../glossary/Glossary-Callback_function--c43664cf90.md) which will be passed a single [DOMException](Web-API-DOMException--e2b088cb9e.md) object explaining why the request to create an offer failed.
- `options` *[optional]*
  - : An optional object providing options requested for the offer.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an object containing the same properties as an [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md) object:

- `type`
  - : A string whose value is `"offer"`.
- `sdp`
  - : A string containing the SDP describing the generated offer, to be delivered to the remote peer.

### Exceptions

These exceptions are returned by rejecting the returned promise.
Your rejection handler should examine the received exception to determine which occurred.

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the `RTCPeerConnection` is closed.
- `NotReadableError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if no certificate or set of certificates was provided for securing the connection, and `createOffer()` was unable to create a new one.
    Since all WebRTC connections are required to be secured, that results in an error.
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if examining the state of the system to determine resource availability in order to generate the offer failed for some reason.

## Examples

Here we see a handler for the [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event which creates the offer and sends it to the remote system over a signaling channel.

> [!NOTE]
> Keep in mind that this is part of the signaling process, the transport layer for which is an implementation detail that's entirely up to you.
> In this case, a [WebSocket](Web-API-WebSockets_API--04504fba31.md) connection is used to send a [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) message with a `type` field with the value "video-offer" to the other peer.
> The contents of the object being passed to the `sendToServer()` function, along with everything else in the promise fulfillment handler, depend entirely on your design.

```js
myPeerConnection
  .createOffer()
  .then((offer) => myPeerConnection.setLocalDescription(offer))
  .then(() => {
    sendToServer({
      name: myUsername,
      target: targetUsername,
      type: "video-offer",
      sdp: myPeerConnection.localDescription,
    });
  })
  .catch((reason) => {
    // An error occurred, so handle the failure to connect
  });
```

In this code, the offer is created, and once successful, the local end of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) is configured to match by passing the offer (which is represented using an object in the same shape as [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md)) into [setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md).
Once that's done, the offer is sent to the remote system over the signaling channel; in this case, by using a custom function called `sendToServer()`.
The implementation of the signaling server is independent from the WebRTC specification, so it doesn't matter how the offer is sent as long as both the caller and potential receiver are using the same one.

Use [Promise.catch()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise-catch--bbb1d04e41.md) to trap and handle errors.

See [Signaling and video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md) for the complete example from which this snippet is derived; this will help you to understand how the signaling code here works.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createOffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createOffer)
