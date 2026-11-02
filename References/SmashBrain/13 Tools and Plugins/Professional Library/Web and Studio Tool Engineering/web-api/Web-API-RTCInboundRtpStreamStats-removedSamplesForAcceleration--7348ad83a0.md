---
title: 'MDN — RTCInboundRtpStreamStats: removedSamplesForAcceleration property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/removedSamplesForAcceleration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f841016d61e43aa71eddca7fd18b9485fab76b745d7d63da1bd912579be53f5f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 227
---

# MDN — RTCInboundRtpStreamStats: removedSamplesForAcceleration property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Jitter](../glossary/Glossary-Jitter--b19f88a894.md) · [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md) · [RTCInboundRtpStreamStats: insertedSamplesForDeceleration property](Web-API-RTCInboundRtpStreamStats-insertedSamplesForDeceleration--06f0a3da12.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/removedSamplesForAcceleration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcinboundrtpstreamstats/removedsamplesforacceleration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcinboundrtpstreamstats/removedsamplesforacceleration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_inbound-rtp.removedSamplesForAcceleration`

## Reference text

The **`removedSamplesForAcceleration`** property of the [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md) dictionary accumulates the difference between the number of samples played out of the [jitter buffer](../glossary/Glossary-Jitter--b19f88a894.md) and the number of samples received while audio playout is sped up.

The WebRTC jitter buffer sets a target playout delay level such that the inflow and outflow of the jitter buffer should be approximately the same.
If the jitter buffer empties too slowly the audio sample that is next in line to be output may be "behind schedule", and the engine may speed up playout to catch up.
If the engine speeds up playout by removing some audio samples, this property indicates the accumulated number of such removed samples.

Speeding up or slowing down the audio (as tracked with [insertedSamplesForDeceleration](Web-API-RTCInboundRtpStreamStats-insertedSamplesForDeceleration--06f0a3da12.md)) may result in audible warbling or other distortion.
The totals at the end of the call also give you some indication of how many samples or seconds were impacted, and `removedSamplesForAcceleration` can be correlated with [totalSamplesReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/totalSamplesReceived) to get a relative measure of acceleration.
Logging `insertedSamplesForDeceleration` and `removedSamplesForAcceleration` in timeslices can be helpful for isolating the times at which the problem occurred and you can then correlate other metrics in the same timeslice to determine likely causes.

> [!NOTE]
> The value is undefined for video streams.

## Value

A positive integer.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/removedSamplesForAcceleration)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/removedSamplesForAcceleration)

## See also

- [insertedSamplesForDeceleration](Web-API-RTCInboundRtpStreamStats-insertedSamplesForDeceleration--06f0a3da12.md)
- [The better way](https://webrtchacks.com/how-webrtcs-neteq-jitter-buffer-provides-smooth-audio/#post-4560-_mv3ivinthkf5) in "How WebRTC's NetEQ Jitter Buffer Provides Smooth Audio" (webrtchacks.com, June 2025)
