---
title: 'MDN — RTCPeerConnection: iceconnectionstatechange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/iceconnectionstatechange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ab73b50174c6671c267f4675fbd1b61f70a9c150a7244074dcdb80737885e71d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 409
---

# MDN — RTCPeerConnection: iceconnectionstatechange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCIceCandidate: candidate property](Web-API-RTCIceCandidate-candidate--4c2cff5816.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: addIceCandidate() method](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/iceconnectionstatechange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/iceconnectionstatechange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/iceconnectionstatechange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.RTCPeerConnection.iceconnectionstatechange_event`

## Reference text

An **`iceconnectionstatechange`** event is sent to an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) object each time the [ICE](../glossary/Glossary-ICE--30f30bdbea.md) connection state changes during the negotiation process.
The new ICE connection state is available in the object's [iceConnectionState](Web-API-RTCPeerConnection-iceConnectionState--3e63e0e8c0.md) property.

One common task performed by the `iceconnectionstatechange` event listener is to trigger [ICE restart](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md) when the state changes to `failed`.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("iceconnectionstatechange", (event) => { })

oniceconnectionstatechange = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Usage notes

A successful connection attempt will typically involve the state starting at `new`, then transitioning through `checking`, then `connected`, and finally `completed`. However, under certain circumstances, the `connected` state can be skipped, causing a connection to transition directly from the `checking` state to `completed`. This can happen when only the last checked candidate is successful, and the gathering and end-of-candidates signals both occur before the successful negotiation is completed.

### ICE connection state during ICE restarts

When an ICE restart is processed, the gathering and connectivity checking process is started over from the beginning, which will cause the `iceConnectionState` to transition to `connected` if the ICE restart was triggered while in the `completed` state. If ICE restart is initiated while in the transient `disconnected` state, the state transitions instead to `checking`, essentially indicating that the negotiation is ignoring the fact that the connection had been temporarily lost.

### State transitions as negotiation ends

When the negotiation process runs out of candidates to check, the ICE connection transitions to one of two states. If no suitable candidates were found, the state transitions to `failed`. If at least one suitable candidate was successfully identified, the state transitions to `completed`. The ICE layer makes this determination upon receiving the end-of-candidates signal, which is provided by calling [addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md) with a candidate whose [candidate](Web-API-RTCIceCandidate-candidate--4c2cff5816.md) property is an empty string (""), or by setting the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) property [canTrickleIceCandidates](Web-API-RTCPeerConnection-canTrickleIceCandidates--f79cf03052.md) to `false`.

## Examples

An event handler for this event can be added using the `oniceconnectionstatechange` property or by using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) on the `RTCPeerConnection`.

In this example, a handler for `iceconnectionstatechange` is set up to update a call state indicator by using the value of [iceConnectionState](Web-API-RTCPeerConnection-iceConnectionState--3e63e0e8c0.md) to create a string which corresponds to the name of a CSS class that we can assign to the status indicator to cause it to reflect the current state of the connection.

```js
pc.addEventListener("iceconnectionstatechange", (ev) => {
  let stateElem = document.querySelector("#call-state");
  stateElem.className = `${pc.iceConnectionState}-state`;
});
```

This can also be written as:

```js
pc.oniceconnectionstatechange = (ev) => {
  let stateElem = document.querySelector("#call-state");
  stateElem.className = `${pc.iceConnectionState}-state`;
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/iceconnectionstatechange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/iceconnectionstatechange_event)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
- [RTCPeerConnection.iceConnectionState](Web-API-RTCPeerConnection-iceConnectionState--3e63e0e8c0.md)
