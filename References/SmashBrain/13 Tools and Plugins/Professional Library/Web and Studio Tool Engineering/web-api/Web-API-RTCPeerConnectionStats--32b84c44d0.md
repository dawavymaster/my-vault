---
title: MDN — RTCPeerConnectionStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5cc2902e4e21768922446f0ed60d0c23274fcd4dbdd459299f0a4ef38d930075
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 343
---

# MDN — RTCPeerConnectionStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: readyState property](Web-API-RTCDataChannel-readyState--3990cdc823.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: getStats() method](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) · [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnectionstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnectionstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport.type_peer-connection`

## Reference text

The **`RTCPeerConnectionStats`** dictionary of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) provides information about the high-level peer connection ([RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)).

In particular, it provides the number of unique data channels that have been opened, and the number of opened channels that have been closed.
This allows the current number of open channels to be calculated.

These statistics can be obtained by iterating the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) returned by [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) until you find a report with the [`type`](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionStats/type) of `peer-connection`.

## Instance properties

- [dataChannelsOpened](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionStats/dataChannelsOpened)
  - : A positive integer value indicating the number of unique [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) objects that have entered the [`open`](Web-API-RTCDataChannel-readyState--3990cdc823.md) state during their lifetime.
- [dataChannelsClosed](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionStats/dataChannelsClosed)
  - : A positive integer value indicating the number of unique [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) objects that have left the [`open`](Web-API-RTCDataChannel-readyState--3990cdc823.md) state during their lifetime (channels that transition to [`closing`](Web-API-RTCDataChannel-readyState--3990cdc823.md) or [`closed`](Web-API-RTCDataChannel-readyState--3990cdc823.md) without ever being `open` are not counted in this number).
    A channel will leave the `open` state if either end of the connection or the underlying transport is closed.

### Common instance properties

The following properties are common to all WebRTC statistics objects.

<!-- RTCStats -->

- [id](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionStats/id)
  - : A string that uniquely identifies the object that is being monitored to produce this set of statistics.
- [timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionStats/timestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) object indicating the time at which the sample was taken for this statistics object.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionStats/type)
  - : A string with the value `"peer-connection"`, indicating the type of statistics that the object contains.

## Examples

This example shows a function to return the total number of open connections, or `null` if no statistics are provided.
This might be called in a loop, similar to the approach used in [`RTCPeerConnection.getStats()` example](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md)

The function waits for the result of a call to [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) and then iterates the returned [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) to get just the stats of type `"peer-connection"`.
It then returns the total number of open channels, or `null`, using the data in the report.

```js
async function numberOpenConnections(peerConnection) {
  const stats = await peerConnection.getStats();
  let peerConnectionStats = null;

  for (const report of stats.values()) {
    if (report.type === "peer-connection") {
      peerConnectionStats = report;
      break;
    }
  }

  if (
    peerConnectionStats === null ||
    typeof peerConnectionStats.dataChannelsOpened === "undefined" ||
    typeof peerConnectionStats.dataChannelsClosed === "undefined"
  ) {
    return null;
  }

  return (
    peerConnectionStats.dataChannelsOpened -
    peerConnectionStats.dataChannelsClosed
  );
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionStats)
