---
title: MDN — RTCRtpReceiver
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0e876b90ee81684ecbdf7702013b6696dad58e371e5bf3a97c2012e61d80c631
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 254
---

# MDN — RTCRtpReceiver

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: getStats() method](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) · [RTCRtpReceiver: getCapabilities() static method](Web-API-RTCRtpReceiver-getCapabilities_static--3b86fc9d18.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCRtpReceiver`

## Reference text

The **`RTCRtpReceiver`** interface of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) manages the reception and decoding of data for a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) on an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

## Instance properties

- [RTCRtpReceiver.jitterBufferTarget](Web-API-RTCRtpReceiver-jitterBufferTarget--0b05f157b1.md)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) that indicates an application's preferred hold time for media in the jitter buffer, allowing it influence the tradeoff between playout delay and the risk of running out of audio or video frames due to network jitter.
- [RTCRtpReceiver.track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/track) *[read-only]*
  - : Returns the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) associated with the current `RTCRtpReceiver` instance.
- [RTCRtpReceiver.transport](Web-API-RTCRtpReceiver-transport--c5b68121b4.md) *[read-only]*
  - : Returns the [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) instance over which the media for the receiver's track is received.
- [RTCRtpReceiver.transform](Web-API-RTCRtpReceiver-transform--71668ef32d.md)
  - : An [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) is used to insert a transform stream ([TransformStream](Web-API-TransformStream--11290d7e0d.md)) running in a worker thread into the receiver pipeline, allowing stream transforms to be applied to incoming encoded video and audio frames.

### Obsolete properties

- `rtcpTransport` *[read-only]* *[deprecated]* [Upstream template: non-standard_inline]
  - : This property has been removed; the RTP and RTCP transports have been combined into a single transport. Use the [transport](Web-API-RTCRtpReceiver-transport--c5b68121b4.md) property instead.

## Static methods

- [RTCRtpReceiver.getCapabilities()](Web-API-RTCRtpReceiver-getCapabilities_static--3b86fc9d18.md)
  - : Returns the most optimistic view of the capabilities of the system for receiving media of the given kind.

## Instance methods

- [RTCRtpReceiver.getContributingSources()](Web-API-RTCRtpReceiver-getContributingSources--50e9957509.md)
  - : Returns an array that contains an object for each unique CSRC (contributing source) identifier received by the current `RTCRtpReceiver` in the last ten seconds.
- [RTCRtpReceiver.getParameters()](Web-API-RTCRtpReceiver-getParameters--eb81bd361c.md)
  - : Returns an object that contains information about how the RTC data is to be decoded.
- [RTCRtpReceiver.getStats()](Web-API-RTCRtpReceiver-getStats--8c5b720be9.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) whose fulfillment handler receives a [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) which contains statistics about the incoming streams and their dependencies.
- [RTCRtpReceiver.getSynchronizationSources()](Web-API-RTCRtpReceiver-getSynchronizationSources--0b5b6b52a9.md)
  - : Returns an array that contains an object for each unique SSRC (synchronization source) identifier received by the current `RTCRtpReceiver` in the last ten seconds.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)
- [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)
- [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md)
