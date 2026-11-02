---
title: 'MDN — RTCRtpReceiver: transport property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/transport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 39f3ba55783750e00c1dde94e901c41e44b9cc529cca209057648e9aba79d183
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — RTCRtpReceiver: transport property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/transport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/transport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/transport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCRtpReceiver.transport`

## Reference text

The read-only **`transport`** property of an
[RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) object provides the [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) object
used to interact with the underlying transport over which the receiver is exchanging
Real-time Transport Control Protocol ([RTCP](https://developer.mozilla.org/en-US/docs/Glossary/RTCP)) packets.

This transport is responsible for receiving the data for the media on the receiver's
[track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/track).

## Value

An [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) object representing the underlying transport being
used by the receiver to exchange packets with the remote peer, or `null` if
the receiver isn't yet connected to a transport.

## Description

When the `RTCRtpReceiver` is first created, the value of
`transport` is `null`. This is replaced with an
`RTCDtlsTransport` once the receiver's transport has been established.

Note that when bundling is in effect—that is, when the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
was created with a configuration object whose `bundlePolicy` is `max-compat`
or `max-bundle`—multiple receivers may be sharing the same transport; in this
case, all of them are using the same connection to transmit and/or receive
[RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) and [RTCP](https://developer.mozilla.org/en-US/docs/Glossary/RTCP) packets.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/transport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/transport)
