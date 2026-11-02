---
title: 'MDN — RTCPeerConnection: iceGatheringState property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/iceGatheringState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f7a7e69fa67e337db5aa89df1f9bcbc83264c9180e263581f470fd605c890db0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
---

# MDN — RTCPeerConnection: iceGatheringState property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) · [RTCIceTransport: gatheringState property](Web-API-RTCIceTransport-gatheringState--3f1dc0cd93.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: icegatheringstatechange event](Web-API-RTCPeerConnection-icegatheringstatechange_event--bc39ecde7f.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/iceGatheringState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/icegatheringstate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/icegatheringstate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCPeerConnection.iceGatheringState`

## Reference text

The **`iceGatheringState`** read-only property of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface returns a string that describes the overall ICE gathering state for this connection.
This lets you detect, for example, when collection of ICE candidates has finished.

You can detect when the value of this property changes by watching for an event of type [icegatheringstatechange](Web-API-RTCPeerConnection-icegatheringstatechange_event--bc39ecde7f.md).

Note that **`iceGatheringState`** represents the overall gathering state of the connection, including every [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) used by every [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) and every [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) on the entire connection.
This contrasts with [RTCIceTransport.gatheringState](Web-API-RTCIceTransport-gatheringState--3f1dc0cd93.md), which represents the gathering state for a single transport.

## Value

The possible values are:

- `new`
  - : The peer connection was just created and hasn't done any networking yet.
- `gathering`
  - : The ICE agent is in the process of gathering candidates for the connection.
- `complete`
  - : The ICE agent has finished gathering candidates.
    If something happens that requires collecting new candidates, such as a new interface being added or the addition of a new ICE server, the state will revert to `gathering` to gather those candidates.

## Example

```js
const pc = new RTCPeerConnection();
const state = pc.iceGatheringState;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/iceGatheringState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/iceGatheringState)

## See also

- [icegatheringstatechange](Web-API-RTCPeerConnection-icegatheringstatechange_event--bc39ecde7f.md)
- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
