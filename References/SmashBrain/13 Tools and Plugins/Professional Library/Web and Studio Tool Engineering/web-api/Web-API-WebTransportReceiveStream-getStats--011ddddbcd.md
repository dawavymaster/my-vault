---
title: 'MDN — WebTransportReceiveStream: getStats() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransportReceiveStream/getStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1c2046cd2af57892776ebd25918c0d24cd9ebd33c3cfef0ddc468fbe571dd60a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — WebTransportReceiveStream: getStats() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [WebTransportReceiveStream](Web-API-WebTransportReceiveStream--a593ba8921.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportReceiveStream/getStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportreceivestream/getstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportreceivestream/getstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebTransportReceiveStream.getStats`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`getStats()`** method of the [WebTransportReceiveStream](Web-API-WebTransportReceiveStream--a593ba8921.md) interface asynchronously returns an object containing statistics for the current stream.

The statistics include the total number of ordered bytes that have arrived on this stream (ignoring network overhead, up until the first missing byte) and the total number that have been read by the application.
It therefore provides a measure of how quickly the application is consuming bytes from the server on this particular stream.

## Syntax

```js-nolint
getStats()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an object containing statistics about the current stream.
The returned object has the following properties:

- `timestamp`
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the timestamp at which the statistics were gathered, relative to Jan 1, 1970, UTC.
- `bytesReceived`
  - : A positive integer indicating the number of bytes received by this stream, up to the first missing byte.
    The number does not include any network overhead, and can only increase.
- `bytesRead`
  - : A positive integer indicating the number of bytes the application has read from this `WebTransportReceiveStream` stream.
    This number can only increase, and is always less than or equal to `bytesReceived`.

## Examples

The code snippet below uses `await` to wait on the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by `getStats()`.
When the promise fulfills, the number of bytes that have not yet been read is logged to the console.

```js
const stats = await stream.getStats();
const unConsumedBytes = stats.bytesReceived - stats.bytesRead;
console.log(`Bytes in reader queue: ${unConsumedBytes}`);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportReceiveStream/getStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportReceiveStream/getStats)
