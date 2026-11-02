---
title: 'MDN — RTCRemoteInboundRtpStreamStats: localId property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/localId
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 18264405c41d5ad4cb57fd4092e134756dc68575afde79d69eafde0e7a86ec44
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
---

# MDN — RTCRemoteInboundRtpStreamStats: localId property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCOutboundRtpStreamStats](Web-API-RTCOutboundRtpStreamStats--db8e4241b0.md) · [RTCRemoteInboundRtpStreamStats](Web-API-RTCRemoteInboundRtpStreamStats--56b4774c50.md) · [RTCRemoteInboundRtpStreamStats: ssrc property](Web-API-RTCRemoteInboundRtpStreamStats-ssrc--08c2af9d1b.md) · [RTCRemoteOutboundRtpStreamStats: localId property](Web-API-RTCRemoteOutboundRtpStreamStats-localId--77686470ab.md) · [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/localId) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcremoteinboundrtpstreamstats/localid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcremoteinboundrtpstreamstats/localid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_remote-inbound-rtp.localId`

## Reference text

The [RTCRemoteInboundRtpStreamStats](Web-API-RTCRemoteInboundRtpStreamStats--56b4774c50.md) dictionary's **`localId`** property is a string that can be used to identify the [RTCOutboundRtpStreamStats](Web-API-RTCOutboundRtpStreamStats--db8e4241b0.md) object whose [remoteId](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/remoteId) matches this value.

Together, these two objects provide statistics about the inbound and outbound sides of the same [synchronization source (SSRC)](Web-API-RTCRemoteInboundRtpStreamStats-ssrc--08c2af9d1b.md).

## Value

A string which can be compared to the value of an [RTCOutboundRtpStreamStats](Web-API-RTCOutboundRtpStreamStats--db8e4241b0.md) object's [remoteId](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/remoteId) property to see if the two represent statistics for each of the two sides of the same set of data sent by the local peer.

## Usage notes

You can think of the local and remote views of the same RTP stream as pairs, each of which has a reference back to the other one.
Thus, if an [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) includes a `remote-inbound-rtp` statistics object (of type `RTCRemoteInboundRtpStreamStats`), it should also have a corresponding `outbound-rtp` object.

Both of these provide information about the same batch of packets being sent from the local device to the remote peer.
The difference is that `outbound-rtp` offers statistics about the outgoing data from the local peer's perspective, while `remote-inbound-rtp` provides statistics about the same data from the perspective of the remote peer, as it is received.

## Examples

See the example in [RTCRemoteOutboundRtpStreamStats.localId](Web-API-RTCRemoteOutboundRtpStreamStats-localId--77686470ab.md).
This shows how to correlate statistics about data sent from the remote peer (from the perspective of the remote peer) with the incoming data from the perspective of the local peer.

The code to correlate send data from the perspective of the local peer and received data from the perspective of the remote peer would be almost the same, and can be inferred from that example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/localId)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/localId)
