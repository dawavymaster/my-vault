---
title: MDN — RTCRemoteInboundRtpStreamStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 26e42b8c5268692dcec8eec657534c063b46ef13c3078f47025fa4ec11b63a01
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 464
---

# MDN — RTCRemoteInboundRtpStreamStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Jitter](../glossary/Glossary-Jitter--b19f88a894.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCCodecStats](Web-API-RTCCodecStats--d6de3f0404.md) · [RTCOutboundRtpStreamStats](Web-API-RTCOutboundRtpStreamStats--db8e4241b0.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcremoteinboundrtpstreamstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcremoteinboundrtpstreamstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport.type_remote-inbound-rtp`

## Reference text

The **`RTCRemoteInboundRtpStreamStats`** dictionary of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) is used to report statistics from the remote endpoint about a particular incoming RTP stream.
These will correspond to an outgoing RTP stream at the local end of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

The statistics can be obtained by iterating the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) returned by [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) or [RTCRtpReceiver.getStats()](Web-API-RTCRtpReceiver-getStats--8c5b720be9.md) until you find a report with the [`type`](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/type) of `remote-inbound-rtp`.

## Instance properties

### Remote inbound specific statistics

<!-- RTCRemoteInboundRtpStreamStats -->

- [fractionLost](Web-API-RTCRemoteInboundRtpStreamStats-fractionLost--d0b132f126.md) *[optional]*
  - : A number indicating the fraction of packets lost for this SSRC since the last sender or receiver report.
- [localId](Web-API-RTCRemoteInboundRtpStreamStats-localId--06306cd644.md) *[optional]*
  - : A string that is used to find the local [RTCOutboundRtpStreamStats](Web-API-RTCOutboundRtpStreamStats--db8e4241b0.md) object that shares the same [synchronization source (SSRC)](Web-API-RTCRemoteInboundRtpStreamStats-ssrc--08c2af9d1b.md).
- [roundTripTime](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/roundTripTime) *[optional]*
  - : A number that indicates the estimated round trip time (RTT) for this SSRC, in seconds.
    This property will not exist until valid RTT data has been received.
- [roundTripTimeMeasurements](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/roundTripTimeMeasurements) *[optional]*
  - : A positive integer indicating the total number of valid round trip time measurements received for this [synchronization source (SSRC)](Web-API-RTCRemoteInboundRtpStreamStats-ssrc--08c2af9d1b.md).
- [totalRoundTripTime](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/totalRoundTripTime) *[optional]*
  - : A number indicating the cumulative sum of all round trip time measurements since the beginning of the session, in seconds.
    The average round trip time can be computed by dividing `totalRoundTripTime` by [`roundTripTimeMeasurements`](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/roundTripTimeMeasurements).

### Received RTP stream statistics

<!-- RTCReceivedRtpStreamStats -->

- [jitter](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/jitter) *[optional]*
  - : A number indicating the [packet jitter](../glossary/Glossary-Jitter--b19f88a894.md) for this synchronization source, measured in seconds.
- [packetsLost](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/packetsLost) *[optional]*
  - : An integer indicating the total number of RTP packets lost for this SSRC, as measured at the remote endpoint.
    This value can be negative if duplicate packets were received.
- [packetsReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/packetsReceived) *[optional]* *[experimental]*
  - : A positive integer indicating the total number of RTP packets received for this SSRC, including retransmissions.

### Common RTP stream statistics

<!-- RTCRtpStreamStats -->

- [codecId](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/codecId) *[optional]*
  - : A string that uniquely identifies the object that was inspected to produce the [RTCCodecStats](Web-API-RTCCodecStats--d6de3f0404.md) object associated with this [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) stream.
- [kind](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/kind)
  - : A string indicating whether the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) associated with the stream is an audio or a video track.
- [ssrc](Web-API-RTCRemoteInboundRtpStreamStats-ssrc--08c2af9d1b.md)
  - : A positive integer that identifies the SSRC of the RTP packets in this stream.
- [transportId](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/transportId) *[optional]*
  - : A string that uniquely identifies the object which was inspected to produce the [RTCTransportStats](Web-API-RTCTransportStats--8fa4f5b189.md) object associated with this RTP stream.

### Common instance properties

The following properties are common to all WebRTC statistics objects.

<!-- RTCStats -->

- [id](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/id)
  - : A string that uniquely identifies the object that is being monitored to produce this set of statistics.
- [timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/timestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) object indicating the time at which the sample was taken for this statistics object.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats/type)
  - : A string with the value `"inbound-rtp"`, indicating the type of statistics that the object contains.

## Examples

Given a variable `peerConnection` that is an instance of an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), the code below uses `await` to wait for the statistics report, and then iterates it using `RTCStatsReport.forEach()`.
It then filters the dictionaries for just those reports that have the type of `remote-inbound-rtp` and logs the result.

```js
const stats = await myPeerConnection.getStats();

stats.forEach((report) => {
  if (report.type === "remote-inbound-rtp") {
    console.log("Remote Inbound RTP Stream Stats:");
    console.log(`id: ${report.id}`);
    console.log(`timestamp: ${report.timestamp}`);
    console.log(`transportId: ${report.transportId}`);
    console.log(`ssrc: ${report.ssrc}`);
    console.log(`kind: ${report.kind}`);
    console.log(`codecId: ${report.codecId}`);
    console.log(`packetsReceived: ${report.packetsReceived}`);
    console.log(`packetsLost: ${report.packetsLost}`);
    console.log(`jitter: ${report.jitter}`);
    console.log(`totalRoundTripTime: ${report.totalRoundTripTime}`);
    console.log(
      `roundTripTimeMeasurements: ${report.roundTripTimeMeasurements}`,
    );
    console.log(`roundTripTime: ${report.roundTripTime}`);
    console.log(`localId: ${report.localId}`);
    console.log(`fractionLost: ${report.fractionLost}`);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRemoteInboundRtpStreamStats)

## See also

- [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)
