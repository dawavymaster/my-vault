---
title: 'MDN — RTCIceCandidatePairStats: availableOutgoingBitrate property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/availableOutgoingBitrate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff1921684676c427e1e3e93355a3731a225b139ead49a585c7bcf33896668a33
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — RTCIceCandidatePairStats: availableOutgoingBitrate property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidatePairStats](Web-API-RTCIceCandidatePairStats--1f81a873fe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/availableOutgoingBitrate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatepairstats/availableoutgoingbitrate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatepairstats/availableoutgoingbitrate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_candidate-pair.availableOutgoingBitrate`

## Reference text

The **`availableOutgoingBitrate`** property of the [RTCIceCandidatePairStats](Web-API-RTCIceCandidatePairStats--1f81a873fe.md) dictionary indicates the available outbound capacity of the network connection represented by the candidate pair.
The higher the value, the more bandwidth you can assume is available for outgoing data.

You can get the incoming available bitrate from [availableIncomingBitrate](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/availableIncomingBitrate).

## Value

A number which approximates the amount of available bandwidth for outgoing data on the network connection described by the
`RTCIceCandidatePair`.
The value is reported in bits per second and is computed over a 1-second interval.

The returned value is `undefined` in each of the following situations:

- The underlying implementation doesn't support computing a sender-side estimate of the outgoing bit rate.
- The [RTCIceCandidatePair](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePair) described by this object has never been used.
- The candidate pair was once in use, but no longer is.

The value returned is calculated by adding up the available bit rate for every [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) stream using the connection described by this candidate pair.
The returned value doesn't take into account overhead introduced by underlying protocols, including IP, UDP, or TCP.

> [!NOTE]
> The returned value is computed using a method similar—but not identical—to the Transport Independent Application Specific Maximum (TIAS) described in [RFC 3890](https://www.rfc-editor.org/rfc/rfc3890.html).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/availableOutgoingBitrate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/availableOutgoingBitrate)
