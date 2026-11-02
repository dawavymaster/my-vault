---
title: MDN — RTCVideoSourceStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e9aa7f342cef9f4e8329273e511ef7691a1b9cd3253d9630c54656fc13a8bb01
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 406
---

# MDN — RTCVideoSourceStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCAudioSourceStats](Web-API-RTCAudioSourceStats--371e7fdb29.md) · [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md) · [RTCPeerConnection: getStats() method](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcvideosourcestats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcvideosourcestats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport.type_media-source`
- spec-urls: `https://w3c.github.io/webrtc-stats/#dom-rtcvideosourcestats`

## Reference text

The **`RTCVideoSourceStats`** dictionary of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) provides statistics information about a video track ([MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)) that is attached to one or more senders ([RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)).

These statistics can be obtained by iterating the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) returned by [RTCRtpSender.getStats()](Web-API-RTCRtpSender-getStats--715c5bd310.md) or [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) until you find a report with the [`type`](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats/type) of `media-source` and a [`kind`](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats/kind) of `video`.

> [!NOTE]
> For video information about remotely sourced tracks (that are being received), see [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md).

## Instance properties

- [frames](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats/frames) *[optional]*
  - : A positive number that indicates the total number of frames originating from this video source.
- [framesPerSecond](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats/framesPerSecond) *[optional]*
  - : A positive number that represents the number of frames originating from this video source in the last second.
    This property is not defined on this stats object for the first second of its existence.
- [height](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats/height) *[optional]*
  - : A number that represents the height, in pixels, of the last frame originating from this source.
    This property is not defined on this stats object until after the first frame has been produced.
- [width](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats/width) *[optional]*
  - : A number that represents the width, in pixels, of the most recent frame originating from this source.
    This property is not defined on this stats object until after the first frame has been produced.

### Common media-source properties

The following properties are present in both `RTCVideoSourceStats` and [RTCAudioSourceStats](Web-API-RTCAudioSourceStats--371e7fdb29.md): <!-- RTCMediaSourceStats  -->

- [trackIdentifier](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats/trackIdentifier)
  - : A string that contains the [`id`](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/id) value of the [`MediaStreamTrack`](Web-API-MediaStreamTrack--2bb1ac6396.md) associated with the video source.
- [kind](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats/kind)
  - : A string indicating whether this object represents stats for a video source or a media source. For an `RTCVideoSourceStats` this will always be `video`.

### Common instance properties

The following properties are common to all statistics objects. <!-- RTCStats -->

- [id](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats/id)
  - : A string that uniquely identifies the object that is being monitored to produce this set of statistics.
- [timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats/timestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) object indicating the time at which the sample was taken for this statistics object.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats/type)
  - : A string with the value `"media-source"`, indicating that the object is an instance of either [RTCAudioSourceStats](Web-API-RTCAudioSourceStats--371e7fdb29.md) or `RTCVideoSourceStats`.

## Description

The interface provides statistics about a video media source attached to one or more senders.
The information includes an identifier for the associated `MediaStreamTrack`, along with the height and width of the last frame sent from the source, the number of frames sent from the source, and the frame rate.

## Examples

This example shows how you might iterate the stats object returned from `RTCRtpSender.getStats()` to get the video-specific media-source stats.

```js
// where sender is an RTCRtpSender
const stats = await sender.getStats();
let videoSourceStats = null;

for (const report of stats.values()) {
  if (report.type === "media-source" && report.kind === "video") {
    videoSourceStats = report;
    break;
  }
}

// videoSourceStats will be null if the report did not include video source stats
const frames = videoSourceStats?.frames;
const fps = videoSourceStats?.framesPerSecond;
const width = videoSourceStats?.width;
const height = videoSourceStats?.height;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCVideoSourceStats)
