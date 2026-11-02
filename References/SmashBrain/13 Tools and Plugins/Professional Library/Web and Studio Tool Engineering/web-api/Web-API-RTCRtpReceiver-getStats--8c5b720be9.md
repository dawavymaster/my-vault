---
title: 'MDN — RTCRtpReceiver: getStats() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b902b33813310870e58179d544829678285c31082d45844e1b88de77c09ad273
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — RTCRtpReceiver: getStats() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement: innerText property](Web-API-HTMLElement-innerText--7175173c90.md) · [RTCIceCandidatePairStats](Web-API-RTCIceCandidatePairStats--1f81a873fe.md) · [RTCIceCandidateStats](Web-API-RTCIceCandidateStats--babf4aeeab.md) · [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: getStats() method](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/getstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/getstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpReceiver.getStats`

## Reference text

The [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) method **`getStats()`** asynchronously requests an [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) object which provides statistics about incoming traffic on the owning [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), returning a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) whose fulfillment handler will be called once the results are available.

## Syntax

```js-nolint
getStats()
```

### Parameters

None.

### Return value

A JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is fulfilled once the statistics are available.
The promise's fulfillment handler receives as a parameter a [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) object containing the collected statistics.

The returned statistics include those from all streams which are coming in through the `RTCRtpReceiver`, as well as any of their dependencies.

These might include, for example, statistics with [types](Web-API-RTCStatsReport--2f11e0381d.md): [`inbound-rtp`](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md), [`candidate-pair`](Web-API-RTCIceCandidatePairStats--1f81a873fe.md), [`local-candidate`](Web-API-RTCIceCandidateStats--babf4aeeab.md), [`remote-candidate`](Web-API-RTCIceCandidateStats--babf4aeeab.md).

## Examples

This simple example obtains the statistics for an `RTCRtpReceiver` and updates an element's [innerText](Web-API-HTMLElement-innerText--7175173c90.md) to display the number of packets lost.

```js
receiver.getStats().then((stats) => {
  document.getElementById("lost-packets").innerText = stats.packetsLost;
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getStats)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)
- [RTCRtpSender.getStats()](Web-API-RTCRtpSender-getStats--715c5bd310.md)
- [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md)
