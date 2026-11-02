---
title: 'MDN — RTCPeerConnection: setLocalDescription() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setLocalDescription
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dc472d81d70e20be8272ccb887d1e2de35e4919919caf81305162a52900ce348
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 740
---

# MDN — RTCPeerConnection: setLocalDescription() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: createOffer() method](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) · [RTCPeerConnection: negotiationneeded event](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) · [RTCPeerConnection: signalingState property](Web-API-RTCPeerConnection-signalingState--91e2a3da49.md) · [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setLocalDescription) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/setlocaldescription/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/setlocaldescription/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.setLocalDescription`

## Reference text

The **`setLocalDescription()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface changes the local description associated with the connection.
This description specifies the properties of the local end of the connection, including the media format.
The method takes a single parameter—the session description—and it returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is fulfilled once the description has been changed, asynchronously.

If `setLocalDescription()` is called while a connection is already in place, it means renegotiation is underway (possibly to adapt to changing network conditions).
Because descriptions will be exchanged until the two peers agree on a configuration, the description submitted by calling `setLocalDescription()` does not immediately take effect.
Instead, the current connection configuration remains in place until negotiation is complete. Only then does the agreed-upon configuration take effect.

## Syntax

```js-nolint
setLocalDescription()
setLocalDescription(sessionDescription)

setLocalDescription(sessionDescription, successCallback, errorCallback) // deprecated
```

### Parameters

- `sessionDescription` *[optional]*
  - : An object which specifies the configuration to be applied to the local end of the connection. It should contain the following properties:
    - `type` *[optional]*
      - : A string indicating the type of the session description. If you don't explicitly provide a session description, the WebRTC runtime will try to handle it correctly. If the signaling state is one of `stable`, `have-local-offer`, or `have-remote-pranswer`, the WebRTC runtime automatically creates a new offer and sets that as the new local description. Otherwise, `setLocalDescription()` creates an answer, which becomes the new local description.
    - `sdp` *[optional]*
      - : A string containing the SDP describing the session. If sdp is not provided, it defaults to an empty string. If `type` is `"rollback"`, `sdp` must be null or an empty string.

    If the description is omitted, the WebRTC runtime tries to automatically do the right thing.

    You can also pass an actual [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md) instance, but there's no difference. For this reason, the `RTCSessionDescription` constructor is deprecated.

In older code and documentation, you may see a callback-based version of this function used.
This has been deprecated and its use is **strongly** discouraged, as it will be removed in the future.
You should update any existing code to use the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based version of `setLocalDescription()` instead.
The parameters for the older form of `setLocalDescription()` are described below, to aid in updating existing code.

- `successCallback` *[deprecated]*
  - : A JavaScript [Function](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) which accepts no input parameters to be called once the description has been successfully set.
    At that time, the offer can be sent to a remote peer via the signaling server.
- `errorCallback` *[deprecated]*
  - : A function matching the signature `RTCPeerConnectionErrorCallback` which gets called if the description can't be set.
    It is passed a single [DOMException](Web-API-DOMException--e2b088cb9e.md) object explaining why the request failed.

This deprecated form of the method returns instantaneously without waiting for the actual setting to be done: in case of success, the `successCallback` will be called; in case of failure, the `errorCallback` will be called.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is fulfilled once the value of [RTCPeerConnection.localDescription](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/localDescription) is successfully changed or rejected if the change cannot be applied (for example, if the specified description is incompatible with one or both of the peers on the connection).
The promise's fulfillment handler receives no input parameters.

> [!NOTE]
> The process of changing descriptions actually involves intermediary steps handled by the WebRTC layer to ensure that an active connection can be changed without losing the connection if the change does not succeed.
> See [Pending and current descriptions](Web-API-WebRTC_API-Connectivity--f0252c1622.md) in the WebRTC Connectivity page for more details on this process.

### Deprecated exceptions

When using the deprecated callback-based version of `setLocalDescription()`, the following exceptions may occur:

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md) *[deprecated]*
  - : Thrown if the connection's [signalingState](Web-API-RTCPeerConnection-signalingState--91e2a3da49.md) is `"closed"`, indicating that the connection is not currently open, so negotiation cannot take place.
- `InvalidSessionDescriptionError` [DOMException](Web-API-DOMException--e2b088cb9e.md) *[deprecated]*
  - : Thrown if the `sessionDescription` parameter is invalid.

## Examples

### Implicit descriptions

One of the advantages of the parameter-free form of `setLocalDescription()` is that it lets you simplify your negotiation code substantially.
This is all your [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event handler needs to look like, for the most part.
Just add the signaling server code, which here is represented by the call to `signalRemotePeer()`.

```js
pc.addEventListener("negotiationneeded", async (event) => {
  await pc.setLocalDescription();
  signalRemotePeer({ description: pc.localDescription });
});
```

Other than error handling, that's about it!

### Providing your own offer or answer

The example below shows the implementation of a handler for the [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event that explicitly creates an offer, rather than letting `setLocalDescription()` do it.

```js
async function handleNegotiationNeededEvent() {
  try {
    const offer = await pc.createOffer();
    pc.setLocalDescription(offer);
    signalRemotePeer({ description: pc.localDescription });
  } catch (err) {
    window.reportError(err);
  }
}
```

This begins by creating an offer by calling [createOffer()](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md); when that succeeds, we call `setLocalDescription()`.
We can then send the newly-created offer along to the other peer using the signaling server, which here is done by calling a function
called `signalRemotePeer()`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setLocalDescription)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setLocalDescription)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md)
