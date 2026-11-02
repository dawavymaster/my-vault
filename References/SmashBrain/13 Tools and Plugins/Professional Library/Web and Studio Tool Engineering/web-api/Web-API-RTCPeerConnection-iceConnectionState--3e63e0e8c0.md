---
title: 'MDN — RTCPeerConnection: iceConnectionState property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/iceConnectionState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd8d1892340894bca8215ad78c3c6bd9bd37f76e5b9eef737a3a9a589b145f5c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 359
---

# MDN — RTCPeerConnection: iceConnectionState property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: addIceCandidate() method](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md) · [RTCPeerConnection: iceconnectionstatechange event](Web-API-RTCPeerConnection-iceconnectionstatechange_event--0fd79aa476.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/iceConnectionState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/iceconnectionstate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/iceconnectionstate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCPeerConnection.iceConnectionState`

## Reference text

The **`iceConnectionState`** read-only property of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface returns a string which state of the [ICE](../glossary/Glossary-ICE--30f30bdbea.md) agent associated with the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md): `new`, `checking`, `connected`, `completed`, `failed`, `disconnected`, and `closed`.

It describes the current state of the ICE agent and its connection to the ICE server;
that is, the [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) or [TURN](https://developer.mozilla.org/en-US/docs/Glossary/TURN) server.

You can detect when this value has changed by watching for the [iceconnectionstatechange](Web-API-RTCPeerConnection-iceconnectionstatechange_event--0fd79aa476.md) event.

## Value

The current state of the ICE agent and its connection. The value is one of the following strings:

- `new`
  - : The ICE agent is gathering addresses or is waiting to be given remote candidates through calls to [RTCPeerConnection.addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md) (or both).
- `checking`
  - : The ICE agent has been given one or more remote candidates and is checking pairs of local and remote candidates against one another
    to try to find a compatible match, but has not yet found a pair which will allow the peer connection to be made.
    It is possible that gathering of candidates is also still underway.
- `connected`
  - : A usable pairing of local and remote candidates has been found for all components of the connection, and the connection has been established.
    It is possible that gathering is still underway, and it is also possible that the ICE agent is still checking candidates against one another looking for a better connection to use.
- `completed`
  - : The ICE agent has finished gathering candidates, has checked all pairs against one another, and has found a connection for all components.
- `failed`
  - : The ICE candidate has checked all candidates pairs against one another and has failed to find compatible matches for all components of the connection.
    It is, however, possible that the ICE agent did find compatible connections for some components.
- `disconnected`
  - : Checks to ensure that components are still connected failed for at least one component of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).
    This is a less stringent test than `failed` and may trigger intermittently and resolve just as spontaneously on less reliable networks, or during temporary disconnections.
    When the problem resolves, the connection may return to the `connected` state.
- `closed`
  - : The ICE agent for this [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) has shut down and is no longer handling requests.

## Examples

```js
const pc = new RTCPeerConnection();
const state = pc.iceConnectionState;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/iceConnectionState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/iceConnectionState)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [iceconnectionstatechange](Web-API-RTCPeerConnection-iceconnectionstatechange_event--0fd79aa476.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
