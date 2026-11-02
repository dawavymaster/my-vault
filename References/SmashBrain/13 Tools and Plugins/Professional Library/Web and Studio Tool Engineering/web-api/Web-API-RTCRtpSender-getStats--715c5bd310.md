---
title: 'MDN — RTCRtpSender: getStats() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/getStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 990b456f752cd392d9138f65ab15556f9a281d089f50e08a3ff6d33bd67254fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — RTCRtpSender: getStats() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement: innerText property](Web-API-HTMLElement-innerText--7175173c90.md) · [RTCIceCandidatePairStats](Web-API-RTCIceCandidatePairStats--1f81a873fe.md) · [RTCIceCandidateStats](Web-API-RTCIceCandidateStats--babf4aeeab.md) · [RTCOutboundRtpStreamStats](Web-API-RTCOutboundRtpStreamStats--db8e4241b0.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: getStats() method](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/getStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/getstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/getstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpSender.getStats`

## Reference text

The [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) method **`getStats()`** asynchronously requests an [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) object which provides statistics about outgoing traffic on the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) which owns the sender, returning a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is fulfilled when the results are available.

## Syntax

```js-nolint
getStats()
```

### Parameters

None.

### Return value

A JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is fulfilled once the statistics are available.
The promise's fulfillment handler receives as a parameter a [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) object containing the collected statistics.

The returned `RTCStatsReport` accumulates the statistics for all of the streams being sent using the `RTCRtpSender`, as well as the statistics for any dependencies those streams have.

These might include, for example, statistics with [types](Web-API-RTCStatsReport--2f11e0381d.md): [`outbound-rtp`](Web-API-RTCOutboundRtpStreamStats--db8e4241b0.md), [`candidate-pair`](Web-API-RTCIceCandidatePairStats--1f81a873fe.md), [`local-candidate`](Web-API-RTCIceCandidateStats--babf4aeeab.md), [`remote-candidate`](Web-API-RTCIceCandidateStats--babf4aeeab.md).

## Examples

This simple example obtains the statistics for an `RTCRtpSender` and updates an element's [innerText](Web-API-HTMLElement-innerText--7175173c90.md) to display the current round trip time for requests on the sender.

```js
sender.getStats().then((stats) => {
  document.getElementById("currentRTT").innerText = stats.roundTripTime;
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/getStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/getStats)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)
- [RTCRtpReceiver.getStats()](Web-API-RTCRtpReceiver-getStats--8c5b720be9.md)
- [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md)
