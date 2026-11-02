---
title: MDN — RTCStatsReport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 25adb48ac9b3b392066a6be36b3950b6d6fc1609554a570d235b81ece8743360
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1031
---

# MDN — RTCStatsReport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCAudioSourceStats](Web-API-RTCAudioSourceStats--371e7fdb29.md) · [RTCCertificateStats](Web-API-RTCCertificateStats--cacb6a4ef4.md) · [RTCCodecStats](Web-API-RTCCodecStats--d6de3f0404.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcstatsreport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcstatsreport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport`

## Reference text

The **`RTCStatsReport`** interface of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) provides a statistics report for a [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md), or [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md).

An `RTCStatsReport` instance is a read-only [`Map`-like object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md), in which each key is an identifier for an object for which statistics are being reported, and the corresponding value is a dictionary object providing the statistics.

## Instance properties

- [RTCStatsReport.size](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/size)
  - : Returns the number of items in the `RTCStatsReport` object.

## Instance methods

- [RTCStatsReport.entries()](Web-API-RTCStatsReport-entries--1a0302c7b0.md)
  - : Returns a new [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object that contains a two-member array of `[id, statistic-dictionary]` for each element in the `RTCStatsReport` object, in insertion order.
- [RTCStatsReport.forEach()](Web-API-RTCStatsReport-forEach--6c6e1a74d9.md)
  - : Calls `callbackFn` once for each key-value pair present in the `RTCStatsReport` object, in insertion order.
    If a `thisArg` parameter is provided to `forEach`, it will be used as the `this` value for each callback.
- [RTCStatsReport.get()](Web-API-RTCStatsReport-get--36a7575ec4.md)
  - : Returns the statistics dictionary associated with the passed `id`, or `undefined` if there is none.
- [RTCStatsReport.has()](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/has)
  - : Returns a boolean indicating whether the `RTCStatsReport` contains a statistics dictionary associated with the specified `id`.
- [RTCStatsReport.keys()](Web-API-RTCStatsReport-keys--218ae2aac5.md)
  - : Returns a new [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object that contains the keys (IDs) for each element in the `RTCStatsReport` object, in insertion order.
- [RTCStatsReport.values()](Web-API-RTCStatsReport-values--a6f4bf1129.md)
  - : Returns a new [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object that contains the values (statistics object) for each element in the `RTCStatsReport` object, in insertion order.
- [`RTCStatsReport[Symbol.iterator]()`](Web-API-RTCStatsReport-Symbol-iterator--23c43cc631.md)
  - : Returns a new [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object that contains a two-member array of `[id, statistic-dictionary]` for each element in the `RTCStatsReport` object, in insertion order.

## Description

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an `RTCStatsReport` is returned from the [RTCRtpReceiver.getStats()](Web-API-RTCRtpReceiver-getStats--8c5b720be9.md), [RTCRtpSender.getStats()](Web-API-RTCRtpSender-getStats--715c5bd310.md) and [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) methods.
Calling `getStats()` on an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) lets you specify whether you wish to obtain outbound statistics, inbound statistics, or statistics for the whole connection.
The [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) and [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) versions of `getStats()` only return inbound and outbound statistics, respectively.

The statistics report is a read-only [`Map`-like](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) object: an ordered dictionary, where the properties are `id` strings that uniquely identify the WebRTC object that was inspected to produce a particular set of statistics, and the value is a dictionary object containing those statistics.
A `RTCStatsReport` can be iterated and used the same ways as a read-only `Map`.

The report may contain many different categories of statistics, including inbound and outbound statistics for both the current and remote ends of the peer connection, information about codecs, certificates and media used, and so on.
Each category of statistic is provided in a different type of statistics dictionary object, which can be identified from its [`type`](#type) property.

### Common instance properties

All the dictionary types have the following properties:

- `id`
  - : A string that uniquely identifies the object was monitored to produce the set of statistics.
    This value persists across reports for (at least) the lifetime of the connection.
    Note however that for some statistics the ID may vary between browsers and for subsequent connections, even to the same peer.
- `timestamp`
  - : A high resolution timestamp object ([DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md)) object indicating the time at which the sample was taken.
    Many reported statistics are cumulative values; the timestamp allows rates and averages to be calculated between any two reports, at any desired reporting rate.
- `type`
  - : A string with a value that indicates the type of statistics that the object contains, such as `candidate-pair`, `inbound-rtp`, `certificate`, and so on.
    The [types of statistics and their corresponding objects](#the_statistic_types) are listed below.

Users typically iterate a `RTCStatsReport`, using a [forEach()](Web-API-RTCStatsReport-forEach--6c6e1a74d9.md) or [`for...of`](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) loop, selecting the statistics of interest using the `type` property.
Once a particular statistic object has been identified using its `type`, the `id` property can subsequently be used with [get()](Web-API-RTCStatsReport-get--36a7575ec4.md) to obtain the same statistic report at a different time.

The timestamp can be used to calculate average values for statistics that accumulate over the lifetime of a connection.

### The statistic types

The statistics `type` values and their corresponding dictionaries are listed below.

| type                  | Dictionary                                                               | Description                                                                                                                                                                                                |
| --------------------- | ------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `candidate-pair`      | [RTCIceCandidatePairStats](Web-API-RTCIceCandidatePairStats--1f81a873fe.md)                                  | Statistics describing the change from one [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) to another, such as during an [ICE restart](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md).                         |
| `certificate`         | [RTCCertificateStats](Web-API-RTCCertificateStats--cacb6a4ef4.md)                                       | Statistics about a certificate being used by an [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md).                                                                                                                            |
| `codec`               | [RTCCodecStats](Web-API-RTCCodecStats--d6de3f0404.md)                                             | Statistics about a specific codec being used by streams being sent or received by this connection.                                                                                                         |
| `data-channel`        | [RTCDataChannelStats](Web-API-RTCDataChannelStats--688982478d.md)                                       | Statistics related to one [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) on the connection.                                                                                                                                 |
| `inbound-rtp`         | [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md)                                  | Statistics describing the state of one of the connection's inbound data streams.                                                                                                                           |
| `local-candidate`     | [RTCIceCandidateStats](Web-API-RTCIceCandidateStats--babf4aeeab.md)                                      | Statistics about a local ICE candidate associated with the connection's [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md)s.                                                                                                   |
| `media-source`        | [RTCAudioSourceStats](Web-API-RTCAudioSourceStats--371e7fdb29.md) or [RTCVideoSourceStats](Web-API-RTCVideoSourceStats--a4a9730dd2.md) | Statistics about the media produced by the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) attached to an RTP sender. The dictionary this key maps to depends on the track's [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind). |
| `outbound-rtp`        | [RTCOutboundRtpStreamStats](Web-API-RTCOutboundRtpStreamStats--db8e4241b0.md)                                 | Statistics describing the state of one of the outbound data streams on this connection.                                                                                                                    |
| `peer-connection`     | [RTCPeerConnectionStats](Web-API-RTCPeerConnectionStats--32b84c44d0.md)                                    | Statistics describing the state of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).                                                                                                                                   |
| `remote-candidate`    | [RTCIceCandidateStats](Web-API-RTCIceCandidateStats--babf4aeeab.md)                                      | Statistics about a remote ICE candidate associated with the connection's [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md)s.                                                                                                  |
| `remote-inbound-rtp`  | [RTCRemoteInboundRtpStreamStats](Web-API-RTCRemoteInboundRtpStreamStats--56b4774c50.md)                            | Statistics describing the state of the inbound data stream from the perspective of the remote peer.                                                                                                        |
| `remote-outbound-rtp` | [RTCRemoteOutboundRtpStreamStats](Web-API-RTCRemoteOutboundRtpStreamStats--859bb62127.md)                           | Statistics describing the state of the outbound data stream from the perspective of the remote peer.                                                                                                       |
| `transport`           | [RTCTransportStats](Web-API-RTCTransportStats--8fa4f5b189.md)                                         | Statistics about a transport used by the connection.                                                                                                                                                       |

## Examples

### Iterate report from an RTCPeerConnection using forEach loop

This example logs shows how you might log video-related statistics for the local [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) responsible for receiving streamed media.

Given a variable `myPeerConnection`, which is an instance of `RTCPeerConnection`, the code uses `await` to wait for the statistics report, and then iterates it using [RTCStatsReport.forEach()](Web-API-RTCStatsReport-forEach--6c6e1a74d9.md).
It then filters the dictionaries for just those reports that have the `type` of `inbound-rtp` and `kind` of `video`.

```js
const stats = await myPeerConnection.getStats();

stats.forEach((report) => {
  if (report.type === "inbound-rtp" && report.kind === "video") {
    // Log the frame rate
    console.log(report.framesPerSecond);
  }
});
```

### Iterate report from an RTCRtpSender using a for...of loop

This example shows how you might iterate the outbound statistics from an [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md).

The code follows a similar pattern to the previous example, but iterates using a `for...of`-loop on the [RTCStatsReport.values()](Web-API-RTCStatsReport-values--a6f4bf1129.md), and filters on the `type` of `outbound-rtp`.
It assumes you already have an `RTCRtpSender` object named "sender".

```js
const stats = await sender.getStats();

for (const stat of stats.values()) {
  if (stat.type !== "outbound-rtp") continue;
  Object.keys(stat).forEach((statName) => {
    console.log(`${statName}: ${stat[statName]}`);
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
- [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md), [RTCRtpReceiver.getStats()](Web-API-RTCRtpReceiver-getStats--8c5b720be9.md), and [RTCRtpSender.getStats()](Web-API-RTCRtpSender-getStats--715c5bd310.md)
