---
title: MDN — RTCAudioSourceStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1acd704760fde1414effe99afb0c7f082f89e7c3264b5cf69774c32f1eb27db5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 658
---

# MDN — RTCAudioSourceStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCAudioSourceStats: totalAudioEnergy property](Web-API-RTCAudioSourceStats-totalAudioEnergy--a055e2c239.md) · [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md) · [RTCPeerConnection: getStats() method](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcaudiosourcestats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcaudiosourcestats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport.type_media-source`
- spec-urls: `https://w3c.github.io/webrtc-stats/#dom-rtcaudiosourcestats`

## Reference text

The **`RTCAudioSourceStats`** dictionary of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) provides statistics information about an audio track ([MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)) that is attached to one or more senders ([RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)).

These statistics can be obtained by iterating the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) returned by [RTCRtpSender.getStats()](Web-API-RTCRtpSender-getStats--715c5bd310.md) or [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) until you find a report with the [`type`](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats/type) of `media-source` and a [`kind`](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats/kind) of `audio`.

> [!NOTE]
> For audio information about remotely sourced tracks (that are being received), see [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md).

## Instance properties

- [audioLevel](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats/audioLevel) *[experimental]**[optional]*
  - : A number that represents the audio level of the media source.
- [totalAudioEnergy](Web-API-RTCAudioSourceStats-totalAudioEnergy--a055e2c239.md) *[experimental]**[optional]*
  - : A number that represents the total audio energy of the media source over the lifetime of the stats object.
- [totalSamplesDuration](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats/totalSamplesDuration) *[experimental]**[optional]*
  - : A number that represents the total duration of all samples produced by the media source over the lifetime of the stats object.

### Common media-source properties

The following properties are present in both `RTCAudioSourceStats` and [RTCVideoSourceStats](Web-API-RTCVideoSourceStats--a4a9730dd2.md): <!-- RTCMediaSourceStats  -->

- [trackIdentifier](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats/trackIdentifier)
  - : A string that contains the [`id`](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/id) value of the [`MediaStreamTrack`](Web-API-MediaStreamTrack--2bb1ac6396.md) associated with the audio source.
- [kind](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats/kind)
  - : A string indicating whether this object represents stats for a video source or a media source. For an `RTCAudioSourceStats` this will always be `audio`.

### Common instance properties

The following properties are common to all statistics objects. <!-- RTCStats -->

- [id](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats/id)
  - : A string that uniquely identifies the object that is being monitored to produce this set of statistics.
- [timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats/timestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) object indicating the time at which the sample was taken for this statistics object.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats/type)
  - : A string with the value `"media-source"`, indicating that the object is an instance of either `RTCAudioSourceStats` or [RTCVideoSourceStats](Web-API-RTCVideoSourceStats--a4a9730dd2.md).

## Description

The interface provides statistics about an audio media source attached to one or more senders.
The information includes the current audio level, averaged over a short (implementation dependent) duration.

The statistics also include the accumulated total energy and total sample duration, at a particular timestamp.
The totals can be used to determine the average audio level over the lifetime of the stats object.
You can calculate a root mean square (RMS) value in the same units as `audioLevel` using the following formula:

<!-- prettier-ignore-start -->
<math display="block">
  <semantics><msqrt><mfrac><mi>totalAudioEnergy</mi><mi>totalSamplesDuration</mi></mfrac></msqrt><annotation encoding="TeX">\sqrt{\frac{totalAudioEnergy}{totalSamplesDuration}}</annotation></semantics>
</math>
<!-- prettier-ignore-end -->

You can also use the accumulated totals to calculate the average audio level over an arbitrary time period.

The total audio energy of the stats object is accumulated by adding the energy of every sample over the lifetime of the stats object, while the total duration is accumulated by adding the duration of each sample.
The energy of each sample is determined using the following formula, where `sample_level` is the level of the sample, `max_level` is the highest-intensity encodable value, and `duration` is the duration of the sample in seconds:

<!-- prettier-ignore-start -->
<math display="block">
  <semantics><mrow><mi>duration</mi><mo>×</mo><msup><mrow><mo>(</mo><mfrac><mi>sample_level</mi><mi>max_level</mi></mfrac><mo>)</mo></mrow><mn>2</mn></msup></mrow><annotation encoding="TeX">duration \times⁢ \left(\left(\right. \frac{sample{\_}level}{max{\_}level} \left.\right)\right)^{2}</annotation></semantics>
</math>
<!-- prettier-ignore-end -->

The average audio level between any two different `getStats()` calls, over any duration, can be calculated using the following equation:

<!-- prettier-ignore-start -->
<math display="block">
  <semantics><msqrt><mfrac><mrow><msub><mi>totalAudioEnergy</mi><mn>2</mn></msub><mo>-</mo><msub><mi>totalAudioEnergy</mi><mn>1</mn></msub></mrow><mrow><msub><mi>totalSamplesDuration</mi><mn>2</mn></msub><mo>-</mo><msub><mi>totalSamplesDuration</mi><mn>1</mn></msub></mrow></mfrac></msqrt><annotation encoding="TeX">\sqrt{\frac{\left(totalAudioEnergy\right)_{2} - \left(totalAudioEnergy\right)_{1}}{\left(totalSamplesDuration\right)_{2} - \left(totalSamplesDuration\right)_{1}}}</annotation></semantics>
</math>
<!-- prettier-ignore-end -->

## Examples

This example shows how you might iterate the stats object returned from `RTCRtpSender.getStats()` to get the audio source stats, and then extract the `audioLevel`.

```js
// where sender is an RTCRtpSender
const stats = await sender.getStats();
let audioSourceStats = null;

for (const report of stats.values()) {
  if (report.type === "media-source" && report.kind === "audio") {
    audioSourceStats = report;
    break;
  }
}

const audioLevel = audioSourceStats?.audioLevel;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCAudioSourceStats)
