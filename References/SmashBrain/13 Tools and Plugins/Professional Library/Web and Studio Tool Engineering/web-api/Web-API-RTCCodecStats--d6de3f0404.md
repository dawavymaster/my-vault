---
title: MDN — RTCCodecStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a808d89a6544a3a20bf8c116778dd319d1de7da9dc65c7476502e1ae5fe4d624
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 470
---

# MDN — RTCCodecStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [RTCCodecStats: sdpFmtpLine property](Web-API-RTCCodecStats-sdpFmtpLine--59ef18635a.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: getStats() method](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) · [RTCRtpReceiver: getParameters() method](Web-API-RTCRtpReceiver-getParameters--eb81bd361c.md) · [RTCRtpSender: getParameters() method](Web-API-RTCRtpSender-getParameters--01de4e3762.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtccodecstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtccodecstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport.type_codec`

## Reference text

The **`RTCCodecStats`** dictionary of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) provides statistics about a codec used by [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) streams that are being sent or received by the associated [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) object.

These statistics can be obtained by iterating the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) object returned by [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) until you find an entry with the [`type`](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/type) of `codec`.

The codec statistics can be correlated with the inbound or outbound stream statistics (both local and remote) by matching their `codecId` property to the codec's `id`.
For example, if [`RTCInboundRtpStreamStats.codecId`](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/codecId) matches an [`RTCCodecStats.id`](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/id) in the same report, then we know that the codec is being used on this peer connection's inbound stream.
If no stream `codecId` references a codec statistic, then that codec statistic object is deleted — if the codec is used again, the statistics object will be recreated with the same `id`.

Codec objects may be referenced by multiple RTP streams in media sections using the same transport.
In fact, user agents are expected to consolidate information into a single "codec" entry per payload type per transport (unless [sdpFmtpLine](Web-API-RTCCodecStats-sdpFmtpLine--59ef18635a.md) is different when sending or receiving, in which case, different codecs will be needed for encoding and decoding).
Note that other transports will use their own distinct `RTCCodecStats` objects.

## Instance properties

- [channels](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/channels) *[optional]*
  - : A positive number indicating the number of channels supported by the codec.
- [clockRate](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/clockRate) *[optional]*
  - : A positive number containing the media sampling rate.
- [mimeType](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/mimeType)
  - : A string containing the media MIME type/subtype, such as video/VP8.
- [payloadType](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/payloadType)
  - : A positive integer value in the range of 0 to 127 indicating the payload type used in RTP encoding or decoding.
- [sdpFmtpLine](Web-API-RTCCodecStats-sdpFmtpLine--59ef18635a.md) *[optional]*
  - : A string containing the format-specific parameters of the `"a=fmtp"` line in the codec's [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) (if present).
- [transportId](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/transportId)
  - : A string containing the unique identifier of the transport on which this codec is being used.
    This can be used to match to the corresponding [RTCTransportStats](Web-API-RTCTransportStats--8fa4f5b189.md) object.

### Common instance properties

The following properties are common to all WebRTC statistics objects (see [`RTCStatsReport`](Web-API-RTCStatsReport--2f11e0381d.md) for more information):

<!-- RTCStats -->

- [id](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/id)
  - : A string that uniquely identifies the object that is being monitored to produce this set of statistics.
- [timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/timestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) object indicating the time at which the sample was taken for this statistics object.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/type)
  - : A string with the value `"codec"`, indicating the type of statistics the object contains.

## Examples

Given a variable `myPeerConnection`, which is an instance of [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), the code below uses `await` to wait for the statistics report, and then iterates it using `RTCStatsReport.forEach()`.
It then filters the dictionaries for just those reports that have the type of `codec` and logs the result.

```js
const stats = await myPeerConnection.getStats();

stats.forEach((report) => {
  if (report.type === "codec") {
    // Log the codec information
    console.log(report);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats)

## See also

- [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)
- `codecs` option in parameter passed to [RTCRtpTransceiver.setCodecPreferences()](Web-API-RTCRtpTransceiver-setCodecPreferences--2b19d88a18.md) and [RTCRtpSender.setParameters()()](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md).
- `codecs` property in object returned by [RTCRtpSender.getParameters()](Web-API-RTCRtpSender-getParameters--01de4e3762.md) and [RTCRtpReceiver.getParameters()](Web-API-RTCRtpReceiver-getParameters--eb81bd361c.md).
