---
title: 'MDN — RTCRemoteInboundRtpStreamStats: fractionLost property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/fractionLost
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da9855eb963ea67fd3af41a6edfff5f15ebaee92dff5e97483e400bfea046732
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — RTCRemoteInboundRtpStreamStats: fractionLost property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCRemoteInboundRtpStreamStats](Web-API-RTCRemoteInboundRtpStreamStats--56b4774c50.md) · [RTCRemoteInboundRtpStreamStats: ssrc property](Web-API-RTCRemoteInboundRtpStreamStats-ssrc--08c2af9d1b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/fractionLost) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcremoteinboundrtpstreamstats/fractionlost/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcremoteinboundrtpstreamstats/fractionlost/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_remote-inbound-rtp.fractionLost`

## Reference text

The **`fractionLost`** property of the [RTCRemoteInboundRtpStreamStats](Web-API-RTCRemoteInboundRtpStreamStats--56b4774c50.md) dictionary provides a value that can be used to determine the fraction of packets lost for this [synchronization source (SSRC)](Web-API-RTCRemoteInboundRtpStreamStats-ssrc--08c2af9d1b.md) in the last reporting interval.

To convert the value to a percentage, divide it by 256 and multiply by 100.
For example, a value of 20 indicates a 7.8% packet loss.

Note that the value may not be precisely accurate due to the way that it is calculated, but it does provide a quick and convenient measure of the link quality.

## Value

A number giving the fraction packet loss in the last reporting interval, multiplied by 256.
The value is 0 if the calculated packet loss is negative.

> [!NOTE]
> The value comes from the 8-bit `fraction lost` field of the last Sender Report (SR) or Receiver Report (RR) RTCP packet.
> The algorithm for calculating the value is defined in [RFC 3550, Appendix A.3: Determining Number of Packets Expected and Lost](https://datatracker.ietf.org/doc/html/rfc3550#appendix-A.3).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/fractionLost)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/fractionLost)

## See also

- [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html)
- [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html)
