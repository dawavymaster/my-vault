---
title: 'MDN — RTCPeerConnection: setRemoteDescription() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setRemoteDescription
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 79826041edeff9fc48d9199fc159d8564181ec06ffe2d5c81686bc69d268fc72
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1094
---

# MDN — RTCPeerConnection: setRemoteDescription() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCError](Web-API-RTCError--bc0954bbcc.md) · [RTCError: errorDetail property](Web-API-RTCError-errorDetail--7d8986af45.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: currentRemoteDescription property](Web-API-RTCPeerConnection-currentRemoteDescription--952c7ea1dd.md) · [RTCPeerConnection: pendingRemoteDescription property](Web-API-RTCPeerConnection-pendingRemoteDescription--1e32b2db8c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setRemoteDescription) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/setremotedescription/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/setremotedescription/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.setRemoteDescription`

## Reference text

The **`setRemoteDescription()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface sets the specified session description as the remote peer's current offer or answer.
The description specifies the properties of the remote end of the connection, including the media format.
The method takes a single parameter—the session description—and it returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is fulfilled once the description has been changed, asynchronously.

This is typically called after receiving an offer or answer from another peer over the signaling server.
Keep in mind that if `setRemoteDescription()` is called while a connection is already in place, it means renegotiation is underway (possibly to adapt to changing network conditions).

Because descriptions will be exchanged until the two peers agree on a configuration, the description submitted by calling `setRemoteDescription()` does not immediately take effect.
Instead, the current connection configuration remains in place until negotiation is complete.
Only then does the agreed-upon configuration take effect.

## Syntax

```js-nolint
setRemoteDescription(sessionDescription)

// deprecated
setRemoteDescription(sessionDescription, successCallback, errorCallback)
```

### Parameters

- `sessionDescription`
  - : An object which specifies the remote peer's current offer or answer. It should contain the following properties:
    - `type`
      - : A string indicating the type of the session description. See [RTCSessionDescription.type](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription/type).
    - `sdp` *[optional]*
      - : A string containing the SDP describing the session. If sdp is not provided, it defaults to an empty string. If `type` is `"rollback"`, `sdp` must be null or an empty string. See [RTCSessionDescription.sdp](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription/sdp).

    You can also pass an actual [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md) instance, but there's no difference. For this reason, the `RTCSessionDescription` constructor is deprecated.

In older code and documentation, you may see a callback-based version of this function used.
This has been deprecated and its use is _strongly_ discouraged.
You should update any existing code to use the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based version of `setRemoteDescription()` instead.
The parameters for the older form of `setRemoteDescription()` are described below, to aid in updating existing code.

- `successCallback` *[deprecated]*
  - : A JavaScript [Function](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) which accepts no input parameters to be called once the description has been successfully set.
    At that time, the offer can be sent to a remote peer via the signaling server.
- `errorCallback` *[deprecated]*
  - : A function matching the signature `RTCPeerConnectionErrorCallback` which gets called if the description can't be set.
    It is passed a single [DOMException](Web-API-DOMException--e2b088cb9e.md) object explaining why the request failed.

This deprecated form of the method returns instantaneously without waiting for the actual setting to be done: in case of success, the `successCallback` will be called; in case of failure, the `errorCallback` will be called.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is fulfilled once the value of the connection's [remoteDescription](Web-API-RTCPeerConnection-remoteDescription--742a20b300.md) is successfully changed or rejected if the change cannot be applied (for example, if the specified description is incompatible with one or both of the peers on the connection).
The promise fulfillment handler receives no input parameters.

> [!NOTE]
> The process of changing descriptions actually involves intermediary steps handled by the WebRTC layer to ensure that an active connection can be changed without losing the connection if the change does not succeed.
> See [Pending and current descriptions](Web-API-WebRTC_API-Connectivity--f0252c1622.md) in the WebRTC Connectivity page for more details on this process.

### Exceptions

The following exceptions are reported to the rejection handler for the promise returned by `setRemoteDescription()`:

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the content of the description is invalid.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) is closed, or it's in a state that is not compatible with the specified description's
    [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription/type).
    For example, this exception is thrown if the `type` is `rollback` and the signaling state is one of `stable`, `have-local-pranswer`, or `have-remote-pranswer` because you cannot roll back a connection that's either fully established or is in the final stage of becoming connected.
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if an error does not match the ones specified here. This includes identity validation errors.
- [RTCError](Web-API-RTCError--bc0954bbcc.md)
  - : Returned with the [errorDetail](Web-API-RTCError-errorDetail--7d8986af45.md) set to `sdp-syntax-error` if the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) specified by [RTCSessionDescription.sdp](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription/sdp) is not valid.
    The error object's [sdpLineNumber](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/sdpLineNumber) property indicates the line number within the SDP on which the syntax error was detected.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Returned if the `sessionDescription` is missing the [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription/type) property, or no description parameter was provided at all.

When using the deprecated callback-based version of `setRemoteDescription()`, the following exceptions may occur:

- `InvalidStateError` *[deprecated]*
  - : The connection's [signalingState](Web-API-RTCPeerConnection-signalingState--91e2a3da49.md) is `"closed"`, indicating that the connection is not currently open, so negotiation cannot take place.
- `InvalidSessionDescriptionError` *[deprecated]*
  - : The `sessionDescription` parameter is invalid.

## Usage notes

When you call `setRemoteDescription()`, the ICE agent checks to make sure the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) is in either the `stable` or `have-remote-offer` [signalingState](Web-API-RTCPeerConnection-signalingState--91e2a3da49.md).
These states indicate that either an existing connection is being renegotiated or that an offer previously specified by an earlier call to `setRemoteDescription()` is to be replaced with the new offer.
In either of those two cases, we're at the beginning of the negotiation process, and the offer is set as the remote description.

On the other hand, if we're in the middle of an ongoing negotiation and an offer is passed into `setRemoteDescription()`, the ICE agent automatically begins an ICE rollback in order to return the connection to a stable signaling state, then, once the rollback is completed, sets the remote description to the specified offer.
This begins a new negotiation session, with the newly-established offer as the starting point.

Upon starting the new negotiation with the newly-established offer, the local peer is now the callee, even if it was previously the caller.
This happens instead of throwing an exception, thereby reducing the number of potential errors which might occur, and simplifies the processing you need to do when you receive an offer, by eliminating the need to handle the offer/answer process differently depending on whether the local peer is the caller or callee.

> [!NOTE]
> Earlier implementations of WebRTC would throw an exception if an offer was set outside a `stable` or `have-remote-offer` state.

## Examples

Here we see a function which handles an offer received from the remote peer.
This code is derived from the example and tutorial in the article [Signaling and video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md); take a look at that for more details and a more in-depth explanation of what's going on.

```js
function handleOffer(msg) {
  createMyPeerConnection();

  myPeerConnection
    .setRemoteDescription(msg.description)
    .then(() => navigator.mediaDevices.getUserMedia(mediaConstraints))
    .then((stream) => {
      document.getElementById("local_video").srcObject = stream;
      return myPeerConnection.addStream(stream);
    })
    .then(() => myPeerConnection.createAnswer())
    .then((answer) => myPeerConnection.setLocalDescription(answer))
    .then(() => {
      // Send the answer to the remote peer using the signaling server
    })
    .catch(handleGetUserMediaError);
}
```

After creating our [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) and saving it as `myPeerConnection`, we pass the description included in the received offer
message, `msg`, directly into `setRemoteDescription()` to tell the user agent's WebRTC layer what configuration the caller has proposed using.
When our promise fulfillment handler is called, indicating that this has been done, we create a stream, add it to the connection, then create an SDP answer and call [setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) to set that as the configuration at our end of the call before forwarding that answer to the caller.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setRemoteDescription)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setRemoteDescription)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [RTCPeerConnection.remoteDescription](Web-API-RTCPeerConnection-remoteDescription--742a20b300.md),
  [RTCPeerConnection.pendingRemoteDescription](Web-API-RTCPeerConnection-pendingRemoteDescription--1e32b2db8c.md),
  [RTCPeerConnection.currentRemoteDescription](Web-API-RTCPeerConnection-currentRemoteDescription--952c7ea1dd.md)
- [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md)
