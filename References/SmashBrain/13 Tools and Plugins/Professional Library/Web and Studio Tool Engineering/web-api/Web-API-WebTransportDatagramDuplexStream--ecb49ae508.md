---
title: MDN — WebTransportDatagramDuplexStream
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2bb016974bd112ce490d83193164c5bc01cde3415057af4a0a13ec7c4d319444
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 385
---

# MDN — WebTransportDatagramDuplexStream

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [Streams API concepts](Web-API-Streams_API-Concepts--1cad36b13f.md) · [WebTransport: datagrams property](Web-API-WebTransport-datagrams--628029f13b.md) · [WebTransportDatagramDuplexStream: createWritable() method](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md) · [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) · [WritableStream](Web-API-WritableStream--fdacad6a88.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportdatagramduplexstream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportdatagramduplexstream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WebTransportDatagramDuplexStream`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`WebTransportDatagramDuplexStream`** interface of the [WebTransport API](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport%20API) represents a duplex stream that can be used for unreliable transport of datagrams between client and server. Provides access to a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) for reading incoming datagrams, a [WritableStream](Web-API-WritableStream--fdacad6a88.md) for writing outgoing datagrams, and various settings and statistics related to the stream.

This is accessed via the [WebTransport.datagrams](Web-API-WebTransport-datagrams--628029f13b.md) property.

"Unreliable" means that transmission of data is not guaranteed, nor is arrival in a specific order. This is fine in some situations and provides very fast delivery. For example, you might want to transmit regular game state updates where each message supersedes the last one that arrives, and order is not important.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream)

## Instance properties

- [incomingHighWaterMark](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/incomingHighWaterMark) *[deprecated]* [Upstream template: non-standard_inline]
  - : Gets or sets the high water mark for incoming chunks of data — this is the maximum size, in chunks, that the incoming [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)'s internal queue can reach before it is considered full. See [Internal queues and queuing strategies](Web-API-Streams_API-Concepts--1cad36b13f.md) for more information.
- [incomingMaxAge](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/incomingMaxAge)
  - : Gets or sets the maximum age for incoming datagrams, in milliseconds. Returns `null` if no maximum age has been set.
- [maxDatagramSize](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/maxDatagramSize) *[read-only]*
  - : Returns the maximum allowable size of outgoing datagrams, in bytes, that can be written to a [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) obtained via [createWritable()](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md), or the deprecated [writable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/writable) property.
- [outgoingHighWaterMark](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/outgoingHighWaterMark) *[deprecated]* [Upstream template: non-standard_inline]
  - : Gets or sets the high water mark for outgoing chunks of data — this is the maximum size, in chunks, that the outgoing [WritableStream](Web-API-WritableStream--fdacad6a88.md)'s internal queue can reach before it is considered full. See [Internal queues and queuing strategies](Web-API-Streams_API-Concepts--1cad36b13f.md) for more information.
- [outgoingMaxAge](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/outgoingMaxAge)
  - : Gets or sets the maximum age for outgoing datagrams, in milliseconds. Returns `null` if no maximum age has been set.
- [readable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/readable) *[read-only]*
  - : Returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) instance that can be used to read incoming datagrams from the stream.
- [writable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/writable) *[read-only]* *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a [WritableStream](Web-API-WritableStream--fdacad6a88.md) instance that can be used to write outgoing datagrams to the stream.

## Instance methods

- [createWritable()](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md)
  - : Returns a [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) instance that can be used to write outgoing datagrams to the stream.

## Examples

### Writing outgoing datagrams

This code uses the [createWritable()](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md) method, if it is supported, to get a [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) instance that can be used for writing data to the transport.
Otherwise, it falls back to the [writable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/writable) property *[deprecated]* [Upstream template: non-standard_inline], which returns a [WritableStream](Web-API-WritableStream--fdacad6a88.md) object that you can write data to using a writer instead:

```js
const writableStream =
  typeof transport.datagrams.createWritable === "function"
    ? transport.datagrams.createWritable()
    : transport.datagrams.writable; // Deprecated and non-standard

const writer = writableStream.getWriter();
const data1 = new Uint8Array([65, 66, 67]);
const data2 = new Uint8Array([68, 69, 70]);
await writer.ready;
writer.write(data1);
await writer.ready;
writer.write(data2);
```

### Reading incoming datagrams

The [readable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/readable) property returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) object that you can use to receive data from the server:

```js
async function readData() {
  const reader = transport.datagrams.readable.getReader();
  while (true) {
    const { value, done } = await reader.read();
    if (done) {
      break;
    }
    // value is a Uint8Array.
    console.log(value);
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream)

## See also

- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
- [WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets%20API)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [WebTransport over HTTP/3](https://datatracker.ietf.org/doc/html/draft-ietf-webtrans-http3/)
