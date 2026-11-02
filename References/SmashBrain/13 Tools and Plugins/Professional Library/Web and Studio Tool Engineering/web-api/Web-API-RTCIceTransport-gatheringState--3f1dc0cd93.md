---
title: 'MDN — RTCIceTransport: gatheringState property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/gatheringState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9fbb95c32779c8941e7112f38c8724e96f7015db881b9bee86773e0a861c94c1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — RTCIceTransport: gatheringState property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) · [RTCPeerConnection: iceGatheringState property](Web-API-RTCPeerConnection-iceGatheringState--ca8c9c2749.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) · [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/gatheringState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicetransport/gatheringstate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicetransport/gatheringstate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceTransport.gatheringState`

## Reference text

The **`gatheringState`** read-only property of the [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) interface returns a string that indicates the current gathering state of the ICE agent for this transport: `"new"`, `"gathering"`, or `"complete"`.

You can detect when the value of this property changes by watching for an event of type [gatheringstatechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/gatheringstatechange_event).

Note that **`gatheringState`** represents the gathering state of just this transport, while [RTCPeerConnection.iceGatheringState](Web-API-RTCPeerConnection-iceGatheringState--ca8c9c2749.md) represents the overall gathering state of the whole connection, including every [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) used by every [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) and every [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) on the entire connection.

## Value

A string that indicates the current state of the ICE agent's candidate gathering process:

- `"new"`
  - : The [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) is newly created and has not yet started to gather ICE candidates.
- `"gathering"`
  - : The transport is in the process of gathering candidates.
- `"complete"`
  - : The transport has finished gathering ICE candidates and has sent the end-of-candidates indicator to the remote device. The transport won't gather any further candidates unless an [ICE restart](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md) occurs, at which point the gathering process starts over from scratch.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/gatheringState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/gatheringState)
