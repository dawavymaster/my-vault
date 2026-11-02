---
title: 'MDN — RTCOutboundRtpStreamStats: scalabilityMode property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/scalabilityMode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5a1c70f985e9184cd30e59f55dc04e55584b4fff1bc2d7ae1c4391143478c57e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
upstream_status:
- experimental
---

# MDN — RTCOutboundRtpStreamStats: scalabilityMode property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCOutboundRtpStreamStats](Web-API-RTCOutboundRtpStreamStats--db8e4241b0.md) · [RTCPeerConnection: addTransceiver() method](Web-API-RTCPeerConnection-addTransceiver--4bbf59115b.md) · [RTCRtpSender: setParameters() method](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md) · [VideoEncoder: configure() method](Web-API-VideoEncoder-configure--9fa89c6922.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/scalabilityMode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcoutboundrtpstreamstats/scalabilitymode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcoutboundrtpstreamstats/scalabilitymode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_outbound-rtp.scalabilityMode`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/scalabilityMode)

The **`scalabilityMode`** property of the [RTCOutboundRtpStreamStats](Web-API-RTCOutboundRtpStreamStats--db8e4241b0.md) dictionary represents the scalability mode for the RTP stream, if one has been configured.
If not configured, the property is undefined.

The mode is used in [Scalable Video Coding (SVC)](https://w3c.github.io/webrtc-svc/) to define how define how a video stream may be encoded to allow for adaptation to different network conditions and receiver capabilities.
Different codecs allow for various kinds of scalability, such as providing different resolution, different frame rates, or different quality levels for a particular video.

The mode may be configured, for example, by specifying the scalability mode as a parameter option in [VideoEncoder.configure()](Web-API-VideoEncoder-configure--9fa89c6922.md), [RTCRtpSender.setParameters()](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md), or [RTCPeerConnection.addTransceiver()](Web-API-RTCPeerConnection-addTransceiver--4bbf59115b.md).

> [!NOTE]
> The property is undefined for audio streams.

## Value

A string indicating the configured scalability mode, such as "L1T1".
If no mode has been configured, the property is undefined.

The set of allowed modes are defined in [Scalable Video Coding (SVC) Extension for WebRTC](https://w3c.github.io/webrtc-svc/#scalabilitymodes*) (w3c.github.io/webrtc-svc).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/scalabilityMode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/scalabilityMode)
