---
title: 'MDN — RTCPeerConnection: restartIce() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/restartIce
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c1dc1eb324148ae5c58835f7f12641c0cec595fd43bb0386a56e0d6a2bd4a7c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 369
---

# MDN — RTCPeerConnection: restartIce() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: createOffer() method](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) · [RTCPeerConnection: iceconnectionstatechange event](Web-API-RTCPeerConnection-iceconnectionstatechange_event--0fd79aa476.md) · [RTCPeerConnection: negotiationneeded event](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) · [RTCPeerConnection: signalingState property](Web-API-RTCPeerConnection-signalingState--91e2a3da49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/restartIce) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/restartice/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/restartice/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.restartIce`

## Reference text

The **`restartIce()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface allows a web application to request that [ICE](../glossary/Glossary-ICE--30f30bdbea.md) candidate gathering be redone on both ends of the connection.
This simplifies the process by allowing the same method to be used by either the caller or the receiver to trigger an ICE restart.

After `restartIce()` returns, the offer returned by the next call to [createOffer()](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) is automatically configured to trigger ICE restart on both the local peer (once the local peer has been set) and on the remote peer, once the offer is sent across your signaling mechanism and the remote peer has set its description as well.

`restartIce()` causes the
[negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event to be fired on the `RTCPeerConnection` to inform the application that it should perform negotiation using its signaling channel.

If negotiation fails to complete—either due to rollback or because incoming offers are in the process of being negotiated—the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) will remember that you requested ICE restart.
The next time the connection's [signalingState](Web-API-RTCPeerConnection-signalingState--91e2a3da49.md) changes to `stable`, the connection will fire the [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event.
This process continues until an ICE restart has been successfully completed.

## Syntax

```js-nolint
restartIce()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Usage notes

After calling `restartIce()`, the next offer created using [createOffer()](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) will initiate ICE restart once sent to the remote peer over your signaling mechanism.
Restarting ICE essentially resets ICE so that it creates all new candidates using new credentials.
Existing media transmissions continue uninterrupted during this process.

For details about how ICE restart works, see [ICE restart](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md) and [RFC ICE specification](https://www.rfc-editor.org/rfc/rfcICE specification.html).

## Examples

This example creates a handler for the [iceconnectionstatechange](Web-API-RTCPeerConnection-iceconnectionstatechange_event--0fd79aa476.md) event that handles a transition to the `failed` state by restarting ICE in order to try again.

```js
pc.addEventListener("iceconnectionstatechange", (event) => {
  if (pc.iceConnectionState === "failed") {
    /* possibly reconfigure the connection in some way here */
    /* then request ICE restart */
    pc.restartIce();
  }
});
```

With this code in place, a transition to the `failed` state during ICE negotiation will cause a [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event to be fired, in response to which your code should renegotiate as usual.
However, because you have called `restartIce()`, your call to [createOffer()](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) which occurs in the handler for `negotiationneeded` will trigger an ICE restart rather than just a regular renegotiation.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/restartIce)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/restartIce)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
- [Signaling and video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md)
