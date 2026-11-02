---
title: 'MDN — RTCError: errorDetail property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCError/errorDetail
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c302140f0817948c159b28e35e50ab630f6b76ef3b478f24eaceb33a59b18b0c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 266
---

# MDN — RTCError: errorDetail property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) · [RTCError](Web-API-RTCError--bc0954bbcc.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/errorDetail) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcerror/errordetail/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcerror/errordetail/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCError.errorDetail`

## Reference text

*[worker availability: see upstream page]*

The **`errorDetail`** read-only property of the [RTCError](Web-API-RTCError--bc0954bbcc.md) interface is a string indicating the [WebRTC](Web-API-WebRTC_API--69874c4967.md)-specific error code that occurred.

## Value

A read-only string whose value indicates the type of WebRTC-specific error that occurred on an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).
The possible values are:

- `data-channel-failure`
  - : The connection's [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) has failed.
- `dtls-failure`
  - : The negotiation of the [DTLS](https://developer.mozilla.org/en-US/docs/Glossary/DTLS) connection failed, or the connection was terminated with a fatal error.
    The error's [message](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/message) contains details about the nature of the error.
    If a fatal error is _received_, the error object's [receivedAlert](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/receivedAlert) property is set to the value of the DTLS alert received.
    If, on the other hand, a fatal error was _sent_, the [sentAlert](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/sentAlert) property is set to the alert's value.
- `fingerprint-failure`
  - : The remote certificate for the [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) didn't match any of the fingerprints listed in the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP).
    If the remote peer can't match the local certificate against the provided fingerprints, this error doesn't occur, though this situation may result instead in a `dtls-failure` error.
- `hardware-encoder-error`
  - : The hardware encoder doesn't support the given configuration parameters.
- `hardware-encoder-not-available`
  - : The hardware encoder resources required to accomplish the requested operation aren't available.
- `sctp-failure`
  - : The [SCTP](https://developer.mozilla.org/en-US/docs/Glossary/SCTP) negotiation has failed, or the connection has terminated with a fatal error.
    The SCTP cause code can be found in the `RTCError` object's [sctpCauseCode](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/sctpCauseCode) property.
    SCTP error cause codes 1-13 are defined in the SCTP specification: [RFC 4960](https://www.rfc-editor.org/rfc/rfc4960.html).
- `sdp-syntax-error`
  - : The SDP syntax is invalid.
    The error's [sdpLineNumber](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/sdpLineNumber) property indicates the SDP message line number where the error was detected.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/errorDetail)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/errorDetail)
