---
title: MDN — RTCInboundRtpStreamStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4801ace8f30516980238e875ac1bbc9f9f33db3846617eec15b4adecc732b27d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1374
---

# MDN — RTCInboundRtpStreamStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCCodecStats](Web-API-RTCCodecStats--d6de3f0404.md) · [RTCInboundRtpStreamStats: fecPacketsReceived property](Web-API-RTCInboundRtpStreamStats-fecPacketsReceived--3b9e362659.md) · [RTCInboundRtpStreamStats: insertedSamplesForDeceleration property](Web-API-RTCInboundRtpStreamStats-insertedSamplesForDeceleration--06f0a3da12.md) · [RTCInboundRtpStreamStats: jitterBufferDelay property](Web-API-RTCInboundRtpStreamStats-jitterBufferDelay--1252812e14.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcinboundrtpstreamstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcinboundrtpstreamstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport.type_inbound-rtp`

## Reference text

The **`RTCInboundRtpStreamStats`** dictionary of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) is used to report statistics related to the receiving end of an RTP stream on the local end of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

The statistics can be obtained by iterating the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) returned by [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) or [RTCRtpReceiver.getStats()](Web-API-RTCRtpReceiver-getStats--8c5b720be9.md) until you find a report with the [`type`](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/type) of `inbound-rtp`.

## Instance properties

- [audioLevel](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/audioLevel)
  - : A number that indicates the audio level of the received track.
    _Undefined for video streams._
- [bytesReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/bytesReceived)
  - : A positive integer that indicates the total number of bytes that have been received so far for this media source.
- [concealedSamples](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/concealedSamples)
  - : A positive integer that indicates the number of samples that had to be concealed because they were in packets that were lost or arrived too late to be played out.
    _Undefined for video streams._
- [concealmentEvents](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/concealmentEvents)
  - : A positive integer that indicates the number of concealment events, where a single event is counted for all consecutive concealed samples following a non-concealed sample.
    _Undefined for video streams._
- [estimatedPlayoutTimestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/estimatedPlayoutTimestamp) *[experimental]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) that indicates the estimated playout time of this receiver's track.
- [fecPacketsDiscarded](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/fecPacketsDiscarded)
  - : A positive integer value that indicates the number of RTP Forward Error Correction (FEC) packets which have been received for this source, for which the error correction payload was discarded.
- [fecPacketsReceived](Web-API-RTCInboundRtpStreamStats-fecPacketsReceived--3b9e362659.md)
  - : A positive integer value that indicates the total number of Forward Error Correction (FEC) packets received for this source.
- [frameHeight](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/frameHeight)
  - : A positive integer that indicates the height of the last decoded frame, in pixels.
    _Undefined for audio streams and before the first frame is decoded._
- [framesAssembledFromMultiplePackets](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/framesAssembledFromMultiplePackets) *[experimental]*
  - : A positive integer that indicates the total number of correctly decoded frames for this RTP stream that consist of more than one RTP packet.
    _Undefined for audio streams._
- [framesDecoded](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/framesDecoded)
  - : A long integer value that indicates the total number of frames of video which have been correctly decoded so far for this media source. This is the number of frames that would have been rendered if none were dropped.
    _Undefined for audio streams._
- [framesPerSecond](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/framesPerSecond)
  - : A positive integer that indicates the number of frames decoded in the last second.
    _Undefined for audio streams._
- [framesReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/framesReceived)
  - : A positive integer that indicates the total number of complete frames received on this RTP stream.
    _Undefined for audio streams._
- [frameWidth](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/frameWidth)
  - : A positive integer that indicates the width of the last decoded frame, in pixels.
    _Undefined for audio streams and before the first frame is decoded._
- [freezeCount](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/freezeCount) *[experimental]*
  - : A positive integer that indicates the total number of video freezes experienced by this receiver.
    _Undefined for audio streams._
- [headerBytesReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/headerBytesReceived)
  - : A positive integer that indicates the total number of RTP header and padding bytes received for this SSRC, including retransmissions.
- [insertedSamplesForDeceleration](Web-API-RTCInboundRtpStreamStats-insertedSamplesForDeceleration--06f0a3da12.md)
  - : A positive integer that indicates the number of samples inserted to slow playout from the jitter buffer.
    _Undefined for video streams._
- [jitterBufferDelay](Web-API-RTCInboundRtpStreamStats-jitterBufferDelay--1252812e14.md)
  - : A number that indicates the accumulated time that all audio samples and complete video frames have spent in the jitter buffer, in seconds.
- [jitterBufferEmittedCount](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/jitterBufferEmittedCount)
  - : A positive integer indicating the total number of audio samples and/or video frames that have come out of the jitter buffer.
- [jitterBufferMinimumDelay](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/jitterBufferMinimumDelay)
  - : A number that indicates the minimum delay that might be achieved given only the network characteristics such as jitter and packet loss.
- [jitterBufferTargetDelay](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/jitterBufferTargetDelay)
  - : A number that indicates the accumulated target jitter buffer delay.
- [keyFramesDecoded](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/keyFramesDecoded)
  - : A positive integer that indicates the total number of key frames successfully decoded for this RTP media stream.
    _Undefined for audio streams._
- [lastPacketReceivedTimestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/lastPacketReceivedTimestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) that indicates the time at which the last packet was received for this source.
    The [`timestamp`](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/timestamp) property, on the other hand, indicates the time at which the statistics object was generated.
- [mid](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/mid)
  - : A string that uniquely identifies the pairing of source and destination of the transceiver's stream.
    This is the value of the corresponding [RTCRtpTransceiver.mid](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/mid) unless that is null, in which case the statistic property is not present.
- [packetsDiscarded](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/packetsDiscarded)
  - : A positive integer that indicates the total number of RTP packets discarded by the jitter buffer due to late or early-arrival.
- [pauseCount](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/pauseCount) *[experimental]*
  - : A positive integer that indicates the number of video pauses experienced by this receiver.
    _Undefined for audio streams._
- [playoutId](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/playoutId) *[experimental]*
  - : A string that identifies the corresponding [RTCAudioPlayoutStats](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioPlayoutStats) for an audio stream.
    _Undefined for video streams._
- [remoteId](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/remoteId)
  - : A string that identifies the [RTCRemoteOutboundRtpStreamStats](Web-API-RTCRemoteOutboundRtpStreamStats--859bb62127.md) object that provides statistics for the remote peer for this same SSRC.
    This ID is stable across multiple calls to `getStats()`.
- [removedSamplesForAcceleration](Web-API-RTCInboundRtpStreamStats-removedSamplesForAcceleration--7348ad83a0.md)
  - : A positive integer that indicates the number of samples removed from to speed up playout from the jitter buffer.
    _Undefined for video streams._
- [silentConcealedSamples](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/silentConcealedSamples)
  - : A positive integer that indicates the number of silent concealed samples.
    _Undefined for video streams._
- [totalAssemblyTime](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/totalAssemblyTime) *[experimental]*
  - : A number that indicates the total time spent assembling successfully decoded video frames that were transported in multiple RTP packets, in seconds.
    _Undefined for audio streams._
- [totalAudioEnergy](Web-API-RTCInboundRtpStreamStats-totalAudioEnergy--9810877c68.md)
  - : A number that represents the total audio energy of the received track over the lifetime of the stats object.
    _Undefined for video streams._
- [totalDecodeTime](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/totalDecodeTime)
  - : A number that indicates the total time spent decoding frames in this stream, in seconds.
    _Undefined for audio streams._
- [totalFreezesDuration](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/totalFreezesDuration) *[experimental]*
  - : A positive number that indicates the total time that the stream has spent frozen, in seconds.
    _Undefined for audio streams._
- [totalInterFrameDelay](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/totalInterFrameDelay)
  - : A positive number that indicates the total time spent between consecutively rendered frames, recorded just after a frame has been rendered.
    _Undefined for audio streams._
- [totalPausesDuration](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/totalPausesDuration) *[experimental]*
  - : A positive number that indicates the total time that the stream has spent with paused video, in seconds.
    _Undefined for audio streams._
- [totalProcessingDelay](Web-API-RTCInboundRtpStreamStats-totalProcessingDelay--74feef0f62.md)
  - : A positive number that indicates the total time spent processing audio or video samples, in seconds.
- [totalSamplesDuration](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/totalSamplesDuration)
  - : A positive number that indicates the total duration of all samples that have been received, in seconds.
    _Undefined for video streams._
- [totalSamplesReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/totalSamplesReceived)
  - : A positive integer that indicates the total number of samples received on this stream.
    _Undefined for video streams._
- [totalSquaredInterFrameDelay](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/totalSquaredInterFrameDelay)
  - : A positive number that indicates the sum of the square of inter-frame delays between consecutively rendered frames, recorded just after a frame has been rendered.
    _Undefined for audio streams._
- [trackIdentifier](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/trackIdentifier)
  - : A string that provides the [id](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/id) value of the `MediaStreamTrack` associated with the inbound stream.

### Local-only measurements

These properties are computed locally, and are only available to the device receiving the media stream.
Their primary purpose is to examine the error resiliency of the connection, as they provide information about lost packets, lost frames, and how heavily compressed the data is.

- [nackCount](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/nackCount)
  - : A number that indicates the number of times the receiver notified the sender that one or more RTP packets has been lost by sending a Negative ACKnowledgement (NACK, also called "Generic NACK") packet to the sender. This value is only available to the receiver.
- [qpSum](Web-API-RTCInboundRtpStreamStats-qpSum--08d54b8122.md)
  - : A positive integer that provides the sum of the QP values for every frame decoded by this RTP receiver to date on the video track described by this statistics object.
    _Valid only for video streams._

### Statistics measured at the receiver of an RTP stream

<!-- RTCReceivedRtpStreamStats -->

These statistics are measured at the receiving end of an RTP stream, regardless of whether it's local or remote.

- [packetsReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/packetsReceived)
  - : The total number of RTP packets received for this [synchronizing source (SSRC)](Web-API-RTCInboundRtpStreamStats-ssrc--638721c960.md), including retransmissions.
- [packetsLost](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/packetsLost)
  - : The total number of RTP packets lost for this [synchronizing source (SSRC)](Web-API-RTCInboundRtpStreamStats-ssrc--638721c960.md).
    Note that this can be negative, as more packets may be received than the receiver expects.
- [jitter](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/jitter)
  - : Packet jitter for this [synchronizing source (SSRC)](Web-API-RTCInboundRtpStreamStats-ssrc--638721c960.md), measured in seconds.

### Common RTP stream statistics

<!-- RTCRtpStreamStats -->

- [codecId](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/codecId)
  - : A string that uniquely identifies the object which was inspected to produce the [RTCCodecStats](Web-API-RTCCodecStats--d6de3f0404.md) object associated with this [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) stream.
- [kind](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/kind)
  - : A string that indicates whether the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) associated with the stream is an audio or a video track.
- [ssrc](Web-API-RTCInboundRtpStreamStats-ssrc--638721c960.md)
  - : The 32-bit integer that identifies the source of the RTP packets this object provides.
    This value is generated per the [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html) specification.
- [transportId](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/transportId)
  - : A string that uniquely identifies the object which was inspected to produce the [RTCTransportStats](Web-API-RTCTransportStats--8fa4f5b189.md) object associated with this RTP stream.

### Common instance properties

The following properties are common to all WebRTC statistics objects.

<!-- RTCStats -->

- [id](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/id)
  - : A string that uniquely identifies the object that is being monitored to produce this set of statistics.
- [timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/timestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) object that indicates the time at which the sample was taken for this statistics object.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/type)
  - : A string with the value `"inbound-rtp"`, which indicates the type of statistics that the object contains.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats)

## See also

- [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)
