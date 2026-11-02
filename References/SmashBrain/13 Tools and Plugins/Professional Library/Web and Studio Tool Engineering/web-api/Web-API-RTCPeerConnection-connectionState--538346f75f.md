---
title: 'MDN — RTCPeerConnection: connectionState property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/connectionState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d6caf78260761fc82086702c4d10c307c1d3f99f71217fa7bf639c7e1057a663
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 262
---

# MDN — RTCPeerConnection: connectionState property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) · [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) · [RTCIceTransport: state property](Web-API-RTCIceTransport-state--d15517193b.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: connectionstatechange event](Web-API-RTCPeerConnection-connectionstatechange_event--dff1d924b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/connectionState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/connectionstate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/connectionstate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCPeerConnection.connectionState`

## Reference text

The **`connectionState`** read-only property of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface indicates the current state of the peer connection by returning one of the following string values: `new`, `connecting`, `connected`, `disconnected`, `failed`, or `closed`.

This state essentially represents the aggregate state of all ICE transports (which are of type [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) or [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md)) being used by the connection.

When this property's value changes, a [connectionstatechange](Web-API-RTCPeerConnection-connectionstatechange_event--dff1d924b5.md) event is sent to the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) instance.

## Value

A string representing the current state of the connection.
This can take on of the following values:

- `new`
  - : At least one of the connection's [ICE](../glossary/Glossary-ICE--30f30bdbea.md) transports ([RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) or [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) objects) is in the `new` state, and none of them are in one of the following states: `connecting`, `checking`, `failed`, `disconnected`, or all of the connection's transports are in the `closed` state.
- `connecting`
  - : One or more of the [ICE](../glossary/Glossary-ICE--30f30bdbea.md) transports are currently in the process of establishing a connection;
    that is, their [iceConnectionState](Web-API-RTCPeerConnection-iceConnectionState--3e63e0e8c0.md) is either `checking` or `connected`, and no transports are in the `failed` state.
- `connected`
  - : Every [ICE](../glossary/Glossary-ICE--30f30bdbea.md) transport used by the connection is either in use (state `connected` or `completed`) or is closed (state `closed`);
    in addition, at least one transport is either `connected` or `completed`.
- `disconnected`
  - : At least one of the [ICE](../glossary/Glossary-ICE--30f30bdbea.md) transports for the connection is in the `disconnected` state and none of the other transports are in the states: `failed`, `connecting`, or `checking`.
- `failed`
  - : One or more of the [ICE](../glossary/Glossary-ICE--30f30bdbea.md) transports on the connection is in the `failed` state.
- `closed`
  - : The [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) is closed.

## Example

```js
const peerConnection = new RTCPeerConnection(configuration);

// …

const connectionState = peerConnection.connectionState;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/connectionState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/connectionState)

## See also

- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
- [connectionstatechange](Web-API-RTCPeerConnection-connectionstatechange_event--dff1d924b5.md)
- [RTCIceTransport.state](Web-API-RTCIceTransport-state--d15517193b.md)
- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
