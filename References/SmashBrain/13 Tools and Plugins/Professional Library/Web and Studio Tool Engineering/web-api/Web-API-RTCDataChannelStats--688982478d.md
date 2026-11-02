---
title: MDN — RTCDataChannelStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3572ed0a0e2dc50159143c7d528732018e8de1a7516f6c408d92933ec64a4f43
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 317
---

# MDN — RTCDataChannelStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: id property](Web-API-RTCDataChannel-id--c7b233aff4.md) · [RTCDataChannel: label property](Web-API-RTCDataChannel-label--2248a95d39.md) · [RTCDataChannel: message event](Web-API-RTCDataChannel-message_event--c49fe13d38.md) · [RTCDataChannel: readyState property](Web-API-RTCDataChannel-readyState--3990cdc823.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannelstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannelstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport.type_data-channel`

## Reference text

The **`RTCDataChannelStats`** dictionary of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) provides statistics related to one [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) object on the connection.

The report can be obtained by iterating the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) returned by [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) until you find an entry with the [`type`](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/type) of `data-channel`.

The data channels statistics may be correlated to a particular channel by comparing the [`dataChannelIdentifier`](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/dataChannelIdentifier) property to a matching [RTCDataChannel.id](Web-API-RTCDataChannel-id--c7b233aff4.md).

## Instance properties

- [bytesSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/bytesSent) *[optional]*
  - : A positive integer value indicating the total number of payload bytes sent on the associated `RTCDataChannel`.
- [bytesReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/bytesReceived) *[optional]*
  - : A positive integer value indicating the total number of payload bytes received on the associated `RTCDataChannel`.
- [dataChannelIdentifier](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/dataChannelIdentifier) *[optional]*
  - : A positive integer value containing the [id](Web-API-RTCDataChannel-id--c7b233aff4.md) of the associated `RTCDataChannel`.
- [label](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/label) *[optional]*
  - : A string containing the [label](Web-API-RTCDataChannel-label--2248a95d39.md) of the associated `RTCDataChannel`.
- [messagesReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/messagesReceived) *[optional]*
  - : A positive integer value indicating the total number of [`message` events](Web-API-RTCDataChannel-message_event--c49fe13d38.md) fired for received messages on the associated `RTCDataChannel`.
- [messagesSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/messagesSent) *[optional]*
  - : A positive integer value indicating the total number of [`message` events](Web-API-RTCDataChannel-message_event--c49fe13d38.md) fired for sent messages on the channel.
- [protocol](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/protocol) *[optional]*
  - : A string containing the [protocol](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/protocol) of the associated `RTCDataChannel`.
- [state](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/state)
  - : The [readyState](Web-API-RTCDataChannel-readyState--3990cdc823.md) of the associated `RTCDataChannel`.

### Common instance properties

The following properties are common to all WebRTC statistics objects (See [`RTCStatsReport`](Web-API-RTCStatsReport--2f11e0381d.md) for more information).

<!-- RTCStats -->

- [id](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/id)
  - : A string that uniquely identifies the object that is being monitored to produce this set of statistics.
- [timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/timestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) object indicating the time at which the sample was taken for this statistics object.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats/type)
  - : A string with the value `"data-channel"`, indicating the type of statistics that the object contains.

## Examples

Given a variable `myPeerConnection`, which is an instance of [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), the code below uses `await` to wait for the statistics report, and then iterates it using `RTCStatsReport.forEach()`.
It then filters the dictionaries for just those reports that have the type of `data-channel` and logs the result.

```js
const stats = await myPeerConnection.getStats();

stats.forEach((report) => {
  if (report.type === "data-channel") {
    // Log the channel information
    console.log(report);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelStats)
