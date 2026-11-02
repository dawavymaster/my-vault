---
title: 'MDN — RTCInboundRtpStreamStats: fecPacketsReceived property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/fecPacketsReceived
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e8918dd2d8a593530aef3f8096cec2d359b96e1735324765089c4e1b1be98a7b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 255
---

# MDN — RTCInboundRtpStreamStats: fecPacketsReceived property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/fecPacketsReceived) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcinboundrtpstreamstats/fecpacketsreceived/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcinboundrtpstreamstats/fecpacketsreceived/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_inbound-rtp.fecPacketsReceived`

## Reference text

The **`fecPacketsReceived`** property of the [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md) dictionary indicates how many Forward Error Correction (FEC) packets have been received by this RTP receiver from the remote peer.

A FEC packet provides parity information that can be used to attempt to reconstruct RTP data packets which have been corrupted in transit.

## Value

A positive integer value.

## Description

This property indicates the total number of FEC packets which have been received from the remote peer during this RTP session.

Forward Error Correction uses an exclusive-or method to perform parity checks on the received data.
By using the FEC parity information to attempt to reconstruct damaged packets, it is possible to avoid the need to retransmit damaged packets, which in turn helps to reduce lag, or the need to skip damaged frames entirely.

> [!NOTE]
> This counter may also be incremented when FEC packets arrive in-band along with media content; this can happen with Opus, for example.

It's possible that a subset of the FEC packets which have been received were discarded instead of being used.
This can happen if the packets covered by the FEC packets have already been received successfully or have already been reconstructed using a previously-received FEC packet.
This may also happen if the FEC packet arrives outside the window of time in which the client will attempt to use it.

If you wish to know how many of the received packets were discarded, you can examine the value of [fecPacketsDiscarded](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/fecPacketsDiscarded).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/fecPacketsReceived)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/fecPacketsReceived)

## See also

- [RFC 5109](https://www.rfc-editor.org/rfc/rfc5109.html) (RTP Payload Format for Generic Forward Error Correction)
