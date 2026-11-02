---
title: 'MDN — WebTransportSendGroup: getStats() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendGroup/getStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9e91d160967faa62248c7d4318aaf97df369c7ccd1c4a11504c8777607f75999
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 255
---

# MDN — WebTransportSendGroup: getStats() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md) · [WebTransportSendStream](Web-API-WebTransportSendStream--44466f5ab2.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [await](../web-javascript/Web-JavaScript-Reference-Operators-await--a592a78f72.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendGroup/getStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportsendgroup/getstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportsendgroup/getstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebTransportSendGroup.getStats`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`getStats()`** method of the [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an object containing statistics aggregated across all of the [WebTransportSendStream](Web-API-WebTransportSendStream--44466f5ab2.md) objects currently associated with this group.
That is, every stream whose `sendGroup` is set to this `WebTransportSendGroup`.

## Syntax

```js-nolint
getStats()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an object containing aggregated statistics for the group's streams.
The returned object has the following properties:

- `bytesAcknowledged`
  - : A non-negative integer indicating the number of bytes written to the group's streams that have been sent and acknowledged as received by the server, using QUIC's ACK mechanism.
    Only sequential bytes up to, but not including, the first unacknowledged byte of each stream, are counted.
    This number can only increase and is always less than or equal to `bytesSent`.
- `bytesSent`
  - : A non-negative integer indicating the number of bytes written to the group's streams that have been sent at least once (but not necessarily acknowledged).
    This number can only increase, and is always less than or equal to `bytesWritten`.
    Note that this count does not include bytes sent as network overhead (such as packet headers).
- `bytesWritten`
  - : A non-negative integer indicating the number of bytes successfully written to the group's streams.
    This number can only increase.

## Examples

### Basic usage

The code snippet below uses [`await`](../web-javascript/Web-JavaScript-Reference-Operators-await--a592a78f72.md) to wait on the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by `getStats()`, then logs the number of bytes that have been sent across the group's streams but not yet acknowledged:

```js
const stats = await sendGroup.getStats();
const bytesNotAcknowledged = stats.bytesSent - stats.bytesAcknowledged;
console.log(`Bytes sent but not yet acknowledged: ${bytesNotAcknowledged}`);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendGroup/getStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendGroup/getStats)

## See also

- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
