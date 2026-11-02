---
title: 'MDN — RTCIceTransport: selectedcandidatepairchange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/selectedcandidatepairchange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ee6c7eff82641e380417c4892cdcc3deb03e5cf33ec082444d2601b006d3364a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — RTCIceTransport: selectedcandidatepairchange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/selectedcandidatepairchange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicetransport/selectedcandidatepairchange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicetransport/selectedcandidatepairchange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.RTCIceTransport.selectedcandidatepairchange_event`

## Reference text

A **`selectedcandidatepairchange`** event is sent to an [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) when the [ICE](../glossary/Glossary-ICE--30f30bdbea.md) agent selects a new pair of candidates that describe the endpoints of a viable connection.

The pair of candidates is in turn described by an [RTCIceCandidatePair](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePair) object which contains one [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) representing the local end of the connection, and another representing the remote end of the connection.

Together, the candidates can be used to establish a connection to be used by the [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md), and, by extension, by an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("selectedcandidatepairchange", (event) => { })

onselectedcandidatepairchange = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

This example creates an event handler for `selectedcandidatepairchange` that updates a display providing the user information about the progress of the ICE negotiation for an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) called `pc`.

```js
let iceTransport = pc.getSenders()[0].transport.iceTransport;
let localProtoElem = document.getElementById("local-protocol");
let remoteProtoElem = document.getElementById("remote-protocol");

iceTransport.addEventListener("selectedcandidatepairchange", (ev) => {
  let pair = iceTransport.getSelectedCandidatePair();
  localProtoElem.innerText = pair.local.protocol.toUpperCase();
  remoteProtoElem.innerText = pair.remote.protocol.toUpperCase();
});
```

This can also be done by setting the `onselectedcandidatepairchange` event handler property directly.

```js
let iceTransport = pc.getSenders()[0].transport.iceTransport;
let localProtoElem = document.getElementById("local-protocol");
let remoteProtoElem = document.getElementById("remote-protocol");

iceTransport.onselectedcandidatepairchange = (ev) => {
  let pair = iceTransport.getSelectedCandidatePair();
  localProtoElem.innerText = pair.local.protocol.toUpperCase();
  remoteProtoElem.innerText = pair.remote.protocol.toUpperCase();
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/selectedcandidatepairchange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/selectedcandidatepairchange_event)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [WebRTC connectivity](Web-API-WebRTC_API-Connectivity--f0252c1622.md)

### Related RTCIceTransport events

- [statechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/statechange_event)
- [gatheringstatechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/gatheringstatechange_event)

### Related RTCPeerConnection events

- [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md)
- [signalingstatechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/signalingstatechange_event)
- [iceconnectionstatechange](Web-API-RTCPeerConnection-iceconnectionstatechange_event--0fd79aa476.md)
- [icegatheringstatechange](Web-API-RTCPeerConnection-icegatheringstatechange_event--bc39ecde7f.md)
- [connectionstatechange](Web-API-RTCPeerConnection-connectionstatechange_event--dff1d924b5.md)
