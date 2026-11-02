---
title: 'MDN — RTCInboundRtpStreamStats: jitterBufferDelay property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/jitterBufferDelay
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 530ce74523b2ddd26f31150aaf991a1c1b232403d45c34ddc2ba73d23c682b94
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
---

# MDN — RTCInboundRtpStreamStats: jitterBufferDelay property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Jitter](../glossary/Glossary-Jitter--b19f88a894.md) · [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/jitterBufferDelay) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcinboundrtpstreamstats/jitterbufferdelay/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcinboundrtpstreamstats/jitterbufferdelay/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_inbound-rtp.jitterBufferDelay`

## Reference text

The **`jitterBufferDelay`** property of the [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md) dictionary indicates the accumulated time that all audio samples and complete video frames have spent in the [jitter buffer](../glossary/Glossary-Jitter--b19f88a894.md).

For an audio sample the time is calculated from the time that the sample is received by the jitter buffer ("ingest timestamp"), until the time that the sample is emitted ("exit timestamp").
For a video frame, the ingest time is when the first packet in the frame was ingested until the time at which the whole frame exits the buffer.
Note that several audio samples in an RTP packet will have the same ingest timestamp but different exit timestamps, while a video frame might be split across a number of RTP packets.

`jitterBufferDelay` is incremented, along with [jitterBufferEmittedCount](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/jitterBufferEmittedCount), when samples or frames exit the buffer.
The average jitter buffer delay is `jitterBufferDelay / jitterBufferEmittedCount`.

The jitter buffer may hold samples/frames for a longer (or shorter) delay, allowing samples to build up in the buffer so that it can provide a more smooth and continuous playout.
A low and relatively constant `jitterBufferDelay` is desirable, as it indicates the buffer does not need to hold as many frames/samples, and the network is stable.
Higher values might indicate that the network is less reliable or predictable.

Similarly, a steady average delay indicates a more stable network, while a rising average delay indicates growing latency.

## Value

A positive number, in seconds.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/jitterBufferDelay)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/jitterBufferDelay)

## See also

- [jitterBufferEmittedCount](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/jitterBufferEmittedCount)
- [jitterBufferMinimumDelay](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/jitterBufferMinimumDelay)
- [jitterBufferTargetDelay](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/jitterBufferTargetDelay)
