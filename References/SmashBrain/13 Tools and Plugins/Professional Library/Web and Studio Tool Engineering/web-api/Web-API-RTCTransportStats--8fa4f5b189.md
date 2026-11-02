---
title: MDN — RTCTransportStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 355791ddd043158a5b899cbec21edfbc0d09f011f40f72111752a4fe1d8c94df
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 587
---

# MDN — RTCTransportStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) · [RTCIceCandidatePairStats](Web-API-RTCIceCandidatePairStats--1f81a873fe.md) · [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) · [RTCIceTransport: state property](Web-API-RTCIceTransport-state--d15517193b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtctransportstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtctransportstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport.type_transport`

## Reference text

The **`RTCTransportStats`** dictionary of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) provides information about the transport ([RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) and its underlying [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md)) used by a particular candidate pair.

The _BUNDLE_ feature is an SDP extension that allows negotiation to use a single transport for sending and receiving media described by multiple SDP media descriptions.
If the remote endpoint is aware of this feature, all [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) and data channels are bundled onto a single transport at the completion of negotiation.
This is true for current browsers, but if connecting to an older endpoint that is not BUNDLE-aware, then separate transports might be used for different media.
The policy to use in the negotiation is configured in the [`RTCPeerConnection` constructor](Web-API-RTCPeerConnection-RTCPeerConnection--60200b9f8d.md).

These statistics can be obtained by iterating the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) returned by [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) until you find a report with the [`type`](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/type) of `transport`.

## Instance properties

- [bytesReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/bytesReceived) *[optional]*
  - : The total number of payload bytes received on this transport (bytes received, not including headers, padding or ICE connectivity checks).
- [bytesSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/bytesSent) *[optional]*
  - : The total number of payload bytes sent on this transport (bytes sent, not including headers, padding or ICE connectivity checks).
- [dtlsCipher](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/dtlsCipher) *[optional]*
  - : A string indicating the name of the cipher suite used for the DTLS transport, such as `TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256`.
- [dtlsRole](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/dtlsRole) *[optional]*
  - : A string indicating the DTLS role of the associated [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).
    This is one of: `client`, `server`, `unknown` (before the DTLS negotiation starts).
- [dtlsState](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/dtlsState)
  - : A string indicating the current [state](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/state) of the underlying [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md).
    This is one of: `new`, `connecting`, `connected`, `closed`, `failed`.
- [iceLocalUsernameFragment](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/iceLocalUsernameFragment) *[optional]*
  - : A string indicating the local username fragment that uniquely identifies the ICE interaction session managed by this transport.
- [iceRole](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/iceRole) *[optional]*
  - : A string indicating the ICE [`role`](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/role) of the underlying [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md).
    This is one of: `controlled`, `controlling`, or `unknown`.
- [iceState](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/iceState) *[optional]*
  - : A string indicating the current [state](Web-API-RTCIceTransport-state--d15517193b.md) of the underlying [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md).
    This is one of: `new`, `checking`, `connected`, `completed`, `disconnected`, `failed`, or `closed`.
- [localCertificateId](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/localCertificateId) *[optional]*
  - : A string containing the id of the local certificate used by this transport.
    Only present for DTLS transports, and after DTLS has been negotiated.
- [packetsReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/packetsReceived) *[optional]*
  - : The total number of packets received on this transport.
- [packetsSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/packetsSent) *[optional]*
  - : The total number of packets sent over this transport.
- [remoteCertificateId](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/remoteCertificateId) *[optional]*
  - : A string containing the id or the remote certificate used by this transport.
    Only present for DTLS transports, and after DTLS has been negotiated.
- [selectedCandidatePairChanges](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/selectedCandidatePairChanges) *[optional]*
  - : The number of times that the selected candidate pair of this transport has changed.
    The value is initially zero and increases whenever a candidate pair selected or lost.
- [selectedCandidatePairId](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/selectedCandidatePairId) *[optional]*
  - : A string containing the unique identifier for the object that was inspected to produce the [RTCIceCandidatePairStats](Web-API-RTCIceCandidatePairStats--1f81a873fe.md) associated with this transport.
- [srtpCipher](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/srtpCipher) *[optional]*
  - : A string indicating the descriptive name of the protection profile used for the [Secure Real-time Transport Protocol (SRTP)](https://developer.mozilla.org/en-US/docs/Glossary/RTP) transport.
- [tlsVersion](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/tlsVersion) *[optional]*
  - : A string containing the negotiated TLS version.
    This is present for DTLS transports, and only exists after DTLS has been negotiated.

### Common instance properties

The following properties are common to all WebRTC statistics objects.

<!-- RTCStats -->

- [id](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/id)
  - : A string that uniquely identifies the object that is being monitored to produce this set of statistics.
- [timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/timestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) object indicating the time at which the sample was taken for this statistics object.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/type)
  - : A string with the value `"transport"`, indicating the type of statistics that the object contains.

## Examples

This example shows a function to return the transport statistics, or `null` if no statistics are provided.

The function waits for the result of a call to [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) and then iterates the returned [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) to get just the stats of type `"transport"`.
It then returns the statistics, or `null`, using the data in the report.

```js
async function getTransportStats(peerConnection) {
  const stats = await peerConnection.getStats();

  for (const report of stats.values()) {
    if (report.type === "transport") {
      return report;
    }
  }

  return null;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats)
