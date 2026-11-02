---
title: 'MDN — WebTransport: getStats() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/getStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0cfbfc2cbdb2e463cc62c8a41e5ededa01c3a142202c370b97026beccd137196
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 595
---

# MDN — WebTransport: getStats() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [WebTransport](Web-API-WebTransport--2880d15eec.md) · [WebTransport: WebTransport() constructor](Web-API-WebTransport-WebTransport--4ab3672670.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/getStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport/getstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport/getstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebTransport.getStats`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`getStats()`** method of the [WebTransport](Web-API-WebTransport--2880d15eec.md) interface asynchronously returns an object containing HTTP/3 connection statistics.

## Syntax

```js-nolint
getStats()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an object containing HTTP/3 connection statistics.
The returned object may have the following properties/statistics:

- `timestamp`
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the timestamp at which the statistics were gathered, relative to Jan 1, 1970, UTC.
- `bytesSent`
  - : A positive integer indicating the number of bytes sent on the QUIC connection, including retransmissions.
    Note that this count does not include additional data from protocols used by QUIC, such as UDP, or any other outer framing.
- `packetsSent`
  - : A positive integer indicating the number of packets sent on the QUIC connection, including those that are known to have been lost.
- `packetsLost`
  - : A positive integer indicating the number of packets lost on the QUIC connection.
    This value will increase as packets are declared lost, and decrease if they are subsequently received.
- `numOutgoingStreamsCreated`
  - : A positive integer indicating the number of outgoing QUIC streams created on the QUIC connection.
- `numIncomingStreamsCreated`
  - : A positive integer indicating the number of incoming QUIC streams created on the QUIC connection.
- `bytesReceived`
  - : A positive integer indicating the total number of bytes received on the QUIC connection.
    This count includes duplicate data from streams, but does not include additional data for protocols used by QUIC, such as UDP, or any other outer framing.
- `packetsReceived`
  - : A positive integer indicating the total number of packets received on the QUIC connection, including packets that were not processable.
- `smoothedRtt`
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) containing the smoothed [round-trip time (RTT)](https://developer.mozilla.org/en-US/docs/Glossary/Round_Trip_Time) currently observed on the connection, calculated as an exponentially weighted moving average of an endpoint's RTT samples after taking account of acknowledgement delays.
- `rttVariation`
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) containing the mean variation in round-trip time samples currently observed on the connection.
- `minRtt`
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) containing the minimum round-trip time observed on the entire connection.
- `datagrams`
  - : An object containing statistics for datagram transmission over the connection.
    The object has the following properties:
    - `timestamp`
      - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the timestamp at which the statistics were gathered, relative to Jan 1, 1970, UTC.
    - `expiredOutgoing`
      - : A positive integer indicating the number of datagrams that were dropped from the queue for sending because they expired.
        Note that the maximum age before a datagram in the send-queue expires can be found in [`outgoingMaxAge`](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/outgoingMaxAge).
    - `droppedIncoming`
      - : A positive integer indicating the number incoming datagrams that were dropped.
        Incoming datagrams are dropped if the application does not read them before new datagrams overflow the [`readable` stream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/readable) receive queue.
    - `lostOutgoing`
      - : A positive integer indicating the number of sent datagrams that were declared lost.
        Note that a datagram may be declared lost if, for example, no acknowledgement arrived within a timeout, or an acknowledgement for a later datagram was received first.

<!-- Note, this is not in Firefox IDL, and method not yet implemented by others in https://searchfox.org/firefox-main/commit/4e6970cd336f1b642c0be6c9b697b4db5f7b6aeb
- `estimatedSendRate`
  - : A positive integer indicating the estimated rate at which queued data will be sent by the user agent, in bits per second.
    This rate applies to all streams and datagrams that share a `WebTransport` session.
    The member is not present when the session is pooled with others in a shared connection (see [`allowPooling`](Web-API-WebTransport-WebTransport--4ab3672670.md) in the `WebTransport` constructor), or if the user agent does not yet have an estimate.
-->

## Examples

The example below uses `await` to wait on the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by `getStats()`.
When the promise fulfills, the result for the `bytesSent` property in the stats object is logged to the console.

```js
const stats = await transport.getStats();
console.log(`Bytes send: ${stats.bytesSent}`);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/getStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/getStats)
