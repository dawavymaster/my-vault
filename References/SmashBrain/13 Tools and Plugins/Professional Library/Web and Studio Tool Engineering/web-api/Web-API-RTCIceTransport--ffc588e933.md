---
title: MDN — RTCIceTransport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b866bbd9a64a2eb50de5e3befea10fde8eaf7d89e5687be90ab6538dbbfc09b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 510
---

# MDN — RTCIceTransport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceTransport: gatheringState property](Web-API-RTCIceTransport-gatheringState--3f1dc0cd93.md) · [RTCIceTransport: getRemoteCandidates() method](Web-API-RTCIceTransport-getRemoteCandidates--29df226ca5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicetransport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicetransport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCIceTransport`

## Reference text

The **`RTCIceTransport`** interface provides access to information about the [ICE](../glossary/Glossary-ICE--30f30bdbea.md) transport layer over which the data is being sent and received.
This is particularly useful if you need to access state information about the connection.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport)

## Instance properties

_The `RTCIceTransport` interface inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md). It also offers the following properties:_

- [component](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/component) *[read-only]*
  - : The ICE component being used by the transport. The value is one of the strings from the `RTCIceTransport` enumerated type: `{{Glossary("RTP", '"RTP"')}}` or `"RTSP"`.
- [gatheringState](Web-API-RTCIceTransport-gatheringState--3f1dc0cd93.md) *[read-only]*
  - : A string indicating which current gathering state of the ICE agent: `"new"`, `"gathering"`, or `"complete"`.
- [role](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/role) *[read-only]*
  - : Returns a string whose value is either `"controlling"` or `"controlled"`; this indicates whether the ICE agent is the one that makes the final decision as to the candidate pair to use or not.
- [state](Web-API-RTCIceTransport-state--d15517193b.md) *[read-only]*
  - : A string indicating what the current state of the ICE agent is. The value of `state` can be used to determine whether the ICE agent has made an initial connection using a viable candidate pair (`"connected"`), made its final selection of candidate pairs (`"completed"`), or in an error state (`"failed"`), among other states.

## Instance methods

_Also includes methods from [EventTarget](Web-API-EventTarget--2559768534.md), the parent interface._

- [getLocalCandidates()](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/getLocalCandidates)
  - : Returns an array of [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) objects, each describing one of the ICE candidates that have been gathered so far for the local device. These are the same candidates which have already been sent to the remote peer by sending an [icecandidate](Web-API-RTCPeerConnection-icecandidate_event--330cc29600.md) event to the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) for transmission.
- [getLocalParameters()](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/getLocalParameters)
  - : Returns a [RTCIceParameters](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceParameters) object describing the ICE parameters established by a call to the [RTCPeerConnection.setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) method. Returns `null` if parameters have not yet been received.
- [getRemoteCandidates()](Web-API-RTCIceTransport-getRemoteCandidates--29df226ca5.md)
  - : Returns an array of [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) objects, one for each of the remote device's ICE candidates that have been received by the local end of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) and delivered to ICE by calling [addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md).
- [getRemoteParameters()](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/getRemoteParameters)
  - : Returns a [RTCIceParameters](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceParameters) object containing the ICE parameters for the remote device, as set by a call to [RTCPeerConnection.setRemoteDescription()](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md). If `setRemoteDescription()` hasn't been called yet, the return value is `null`.
- [getSelectedCandidatePair()](Web-API-RTCIceTransport-getSelectedCandidatePair--dbfb5c9841.md)
  - : Returns a [RTCIceCandidatePair](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePair) object that identifies the two candidates—one for each end of the connection—that have been selected so far. It's possible that a better pair will be found and selected later; if you need to keep up with this, watch for the [selectedcandidatepairchange](Web-API-RTCIceTransport-selectedcandidatepairchange_event--b440989b9e.md) event. If no candidate pair has been selected yet, the return value is `null`.

## Events

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [gatheringstatechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/gatheringstatechange_event)
  - : Sent to the `RTCIceTransport` object to indicate that the value of the [gatheringState](Web-API-RTCIceTransport-gatheringState--3f1dc0cd93.md) property has changed, indicating a change in this transport's ICE candidate negotiation process.
    Also available through the [ongatheringstatechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/gatheringstatechange_event) event handler property.
- [selectedcandidatepairchange](Web-API-RTCIceTransport-selectedcandidatepairchange_event--b440989b9e.md)
  - : Sent to the `RTCIceTransport` when a new, better pair of candidates has been selected to describe the connectivity between the two peers. This occurs during negotiation or renegotiation, including after an ICE restart, which reuses the existing `RTCIceTransport` objects. The current candidate pair can be obtained using [getSelectedCandidatePair()](Web-API-RTCIceTransport-getSelectedCandidatePair--dbfb5c9841.md).
    Also available using the [onselectedcandidatepairchange](Web-API-RTCIceTransport-selectedcandidatepairchange_event--b440989b9e.md) event handler property.
- [statechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/statechange_event)
  - : Sent to the `RTCIceTransport` instance when the value of the [state](Web-API-RTCIceTransport-state--d15517193b.md) property has changed, indicating that the ICE gathering process has changed state.
    Also available through the [onstatechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/statechange_event) event handler property.

## Examples

tbd

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport)
