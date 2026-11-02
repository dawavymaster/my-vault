---
title: 'MDN — WebTransport: datagrams property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/datagrams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f422f61365c04673cd1eeb2132e74f0421daffdb19592d4521b847e79ee19ca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — WebTransport: datagrams property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [WebTransport](Web-API-WebTransport--2880d15eec.md) · [WebTransportDatagramDuplexStream](Web-API-WebTransportDatagramDuplexStream--ecb49ae508.md) · [WebTransportDatagramDuplexStream: createWritable() method](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md) · [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) · [WritableStream](Web-API-WritableStream--fdacad6a88.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/datagrams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport/datagrams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport/datagrams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.WebTransport.datagrams`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`datagrams`** read-only property of the [WebTransport](Web-API-WebTransport--2880d15eec.md) interface returns a [WebTransportDatagramDuplexStream](Web-API-WebTransportDatagramDuplexStream--ecb49ae508.md) instance that can be used to send and receive datagrams — unreliable data transmission.

"Unreliable" means that transmission of data is not guaranteed, nor is arrival in a specific order. This is fine in some situations and provides very fast delivery. For example, you might want to transmit regular game state updates where each message supersedes the last one that arrives, and order is not important.

## Value

A [WebTransportDatagramDuplexStream](Web-API-WebTransportDatagramDuplexStream--ecb49ae508.md) object.

## Examples

### Writing an outgoing datagram

This code uses the [createWritable()](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md) method, if it is supported, to get a [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) instance that can be used for writing data to the transport.
Otherwise, it falls back to the [writable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/writable) property *[deprecated]* [Upstream template: non-standard_inline], which returns a [WritableStream](Web-API-WritableStream--fdacad6a88.md) object that you can write data to using a writer, for transmission to the server:

```js
const writableStream =
  typeof transport.datagrams.createWritable === "function"
    ? transport.datagrams.createWritable()
    : transport.datagrams.writable; // Deprecated and non-standard.

const writer = writableStream.getWriter();
const data1 = new Uint8Array([65, 66, 67]);
const data2 = new Uint8Array([68, 69, 70]);
await writer.ready;
writer.write(data1);
await writer.ready;
writer.write(data2);
```

### Reading an incoming datagram

The [WebTransportDatagramDuplexStream.readable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/readable) property returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) object that you can use to receive data from the server:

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/datagrams)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/datagrams)

## See also

- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
- [WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets%20API)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [WebTransport over HTTP/3](https://datatracker.ietf.org/doc/html/draft-ietf-webtrans-http3/)
