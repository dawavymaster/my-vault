---
title: MDN — RTCOutboundRtpStreamStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: acad38ffb3c7f8e950d9d29c4b7db1b317dca1c679bff580890a6f9aa173d1fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 766
---

# MDN — RTCOutboundRtpStreamStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCCodecStats](Web-API-RTCCodecStats--d6de3f0404.md) · [RTCOutboundRtpStreamStats: qpSum property](Web-API-RTCOutboundRtpStreamStats-qpSum--1d3a9c94b2.md) · [RTCOutboundRtpStreamStats: qualityLimitationDurations property](Web-API-RTCOutboundRtpStreamStats-qualityLimitationDurations--fb6d71938b.md) · [RTCOutboundRtpStreamStats: qualityLimitationReason property](Web-API-RTCOutboundRtpStreamStats-qualityLimitationReason--6b1698760e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcoutboundrtpstreamstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcoutboundrtpstreamstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport.type_outbound-rtp`

## Reference text

The **`RTCOutboundRtpStreamStats`** dictionary of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) is used to report metrics and statistics related to an outbound [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) stream being sent by an [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md).

The statistics can be obtained by iterating the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) returned by [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) or [RTCRtpSender.getStats()](Web-API-RTCRtpSender-getStats--715c5bd310.md) until you find a report with the [`type`](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/type) of `outbound-rtp`.

## Instance properties

- [active](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/active) *[experimental]*
  - : A boolean that indicates whether this RTP stream is configured to be sent, or is disabled.
- [frameHeight](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/frameHeight)
  - : An integer indicating the height of the last encoded frame, in pixels.
    _Undefined for audio streams._
- [frameWidth](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/frameWidth)
  - : An integer indicating the width of the last encoded frame, in pixels.
    _Undefined for audio streams._
- [framesEncoded](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/framesEncoded)
  - : The number of frames that have been successfully encoded so far for sending on this RTP stream.
    _Undefined for audio streams._
- [framesPerSecond](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/framesPerSecond)
  - : A number that represents the encoded frames sent in the last second.
    _Undefined for audio streams._
- [framesSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/framesSent)
  - : A positive integer that represents the total number of encoded frames sent on this RTP stream.
    _Undefined for audio streams._
- [headerBytesSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/headerBytesSent)
  - : A positive integer that represents the total number of RTP header and padding bytes sent for this SSRC.
- [keyFramesEncoded](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/keyFramesEncoded) *[experimental]*
  - : A positive integer that represents the total number of key frames successfully encoded in this RTP media stream.
    _Undefined for audio streams._
- [mediaSourceId](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/mediaSourceId)
  - : A string that represents the id of the stats object of the track currently attached to the sender of this stream.
- [mid](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/mid)
  - : A string that uniquely identifies the pairing of source and destination of the transceiver's stream.
    This is the value of the corresponding [RTCRtpTransceiver.mid](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/mid) unless that is null, in which case the statistic property is not present.
- [nackCount](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/nackCount)
  - : An integer value indicating the total number of Negative ACKnowledgement (NACK) packets this `RTCRtpSender` has received from the remote [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md).
    This locally-computed value provides an indication of the error resiliency of the connection.
- [qpSum](Web-API-RTCOutboundRtpStreamStats-qpSum--1d3a9c94b2.md)
  - : A 64-bit value containing the sum of the QP values for every frame encoded by this [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md).
    This locally-computed value provides an indication of how heavily compressed the data is.
    _Undefined for audio streams._
- [qualityLimitationDurations](Web-API-RTCOutboundRtpStreamStats-qualityLimitationDurations--fb6d71938b.md) *[experimental]*
  - : A map of the reasons that a media stream's resolution or framerate has been reduced, and the time that the quality was reduced for each reason.
    _Undefined for audio streams._
- [qualityLimitationReason](Web-API-RTCOutboundRtpStreamStats-qualityLimitationReason--6b1698760e.md) *[experimental]*
  - : A string indicating the reason why the stream is being quality-limited.
    One of: `none`, `cpu`, `bandwidth`, or `other`.
    _Undefined for audio streams._
- [remoteId](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/remoteId)
  - : A string which identifies the [RTCRemoteInboundRtpStreamStats](Web-API-RTCRemoteInboundRtpStreamStats--56b4774c50.md) object that provides statistics for the remote peer for this same SSRC.
    This ID is stable across multiple calls to `getStats()`.
- [retransmittedBytesSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/retransmittedBytesSent)
  - : A positive integer that represents the total number of payload bytes retransmitted for the source associated with this stream.
- [retransmittedPacketsSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/retransmittedPacketsSent)
  - : A positive integer that represents the total number of packets retransmitted for the source associated with this stream.
- [rid](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/rid)
  - : A string that indicates the RTP stream ID for a corresponding video stream.
- [scalabilityMode](Web-API-RTCOutboundRtpStreamStats-scalabilityMode--da7151ab8e.md) *[experimental]*
  - : A string that represents the scalability mode for the RTP stream, if one has been configured.
- [targetBitrate](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/targetBitrate)
  - : A number that represents the bit rate that the `RTCRtpSender`'s codec is currently attempting to achieve for the stream.
- [totalEncodeTime](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/totalEncodeTime)
  - : A number that represents the total number of seconds that have been spent encoding the frames encoded for this stream [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md).
    _Undefined for audio streams._
- [totalEncodedBytesTarget](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/totalEncodedBytesTarget) *[deprecated]* [Upstream template: non-standard_inline]
  - : A cumulative sum of the _target_ frame sizes for all of the frames encoded so far.
    This will likely differ from the total of the _actual_ frame sizes.
    _Undefined for audio streams._
- [totalPacketSendDelay](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/totalPacketSendDelay)
  - : A number that represents the total time in seconds that packets have spent buffered locally before being transmitted.

### Sent RTP stream statistics

<!-- RTCSentRtpStreamStats -->

- [bytesSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/bytesSent) *[optional]*
  - : A positive integer indicating the total number of bytes sent for this SSRC, including retransmissions. <!-- [RFC3550] section 6.4.1 -->
- [packetsSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/packetsSent) *[optional]*
  - : A positive integer indicating the total number of RTP packets sent for this SSRC, including retransmissions. <!-- [RFC3550] section 6.4.1 -->

### Common RTP stream statistics

<!-- RTCRtpStreamStats -->

- [codecId](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/codecId) *[optional]*
  - : A string that uniquely identifies the object that was inspected to produce the [RTCCodecStats](Web-API-RTCCodecStats--d6de3f0404.md) object associated with this [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) stream.
- [kind](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/kind)
  - : A string indicating whether the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) associated with the stream is an audio or a video track.
- [ssrc](Web-API-RTCOutboundRtpStreamStats-ssrc--1c5bde2c4e.md)
  - : A positive integer that identifies the SSRC of the RTP packets in this stream.
- [transportId](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/transportId) *[optional]*
  - : A string that uniquely identifies the object which was inspected to produce the [RTCTransportStats](Web-API-RTCTransportStats--8fa4f5b189.md) object associated with this RTP stream.

### Common instance properties

The following properties are common to all WebRTC statistics objects.

<!-- RTCStats -->

- [id](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/id)
  - : A string that uniquely identifies the object that is being monitored to produce this set of statistics.
- [timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/timestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) object indicating the time at which the sample was taken for this statistics object.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats/type)
  - : A string with the value `"outbound-rtp"`, indicating the type of statistics that the object contains.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCOutboundRtpStreamStats)

## See also

- [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)
