---
title: MDN — WebTransportSendStream
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2335abedca9ff51e7586c3b6548c5aa0116b727c757b6a1714acaf24a0e20fae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 270
---

# MDN — WebTransportSendStream

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [Using writable streams](Web-API-Streams_API-Using_writable_streams--32855896d6.md) · [WebTransport](Web-API-WebTransport--2880d15eec.md) · [WebTransport: createBidirectionalStream() method](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md) · [WebTransport: createUnidirectionalStream() method](Web-API-WebTransport-createUnidirectionalStream--0b05fcd3bf.md) · [WebTransportBidirectionalStream](Web-API-WebTransportBidirectionalStream--f045bef05d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportsendstream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportsendstream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WebTransportSendStream`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The `WebTransportSendStream` interface of the [WebTransport API](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport%20API) is a specialized [WritableStream](Web-API-WritableStream--fdacad6a88.md) that is used to send outbound data in both unidirectional or bidirectional [WebTransport](Web-API-WebTransport--2880d15eec.md) streams.

The send stream is a [writable stream](Web-API-Streams_API-Using_writable_streams--32855896d6.md) of [`Uint8Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md), that can be written to in order to send data to a server.
It additionally provides streaming features such as setting the send order, and getting stream statistics.

Objects of this type are not constructed directly.
When creating a unidirectional stream the [WebTransport.createUnidirectionalStream()](Web-API-WebTransport-createUnidirectionalStream--0b05fcd3bf.md) returns an object of this type for sending data.
When creating a bidirectional stream using [WebTransport.createBidirectionalStream()](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md), the method returns a [WebTransportBidirectionalStream](Web-API-WebTransportBidirectionalStream--f045bef05d.md), and the send stream object can be obtained from its [writable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportBidirectionalStream/writable) property.
When a bidirectional stream is initiated by the remote end, an object of this type can similarly be obtained using [WebTransport.incomingBidirectionalStreams](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/incomingBidirectionalStreams).

`WebTransportSendStream` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream)

## Instance properties

_Also inherits properties from its parent interface, [WritableStream](Web-API-WritableStream--fdacad6a88.md)._

- [WebTransportSendStream.sendGroup](Web-API-WebTransportSendStream-sendGroup--1e8c3975f5.md)
  - : The [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md) that this stream is grouped under for the purposes of `sendOrder` prioritization.
- [WebTransportSendStream.sendOrder](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream/sendOrder)
  - : Indicates the send priority of this stream relative to other streams for which the value has been set.

## Instance methods

_Also inherits methods from its parent interface, [WritableStream](Web-API-WritableStream--fdacad6a88.md)._

- [WebTransportSendStream.getStats()](Web-API-WebTransportSendStream-getStats--c2bb145570.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with statistics related to this stream.
- [WebTransportSendStream.getWriter()](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream/getWriter)
  - : Returns a new `WebTransportWriter` object and locks the stream to it. While the stream is locked, no other writer can be acquired until this one is released.

## Examples

See [`WebTransport.incomingUnidirectionalStreams`](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/incomingUnidirectionalStreams) for an example of how to get a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) of `WebTransportSendStream` objects.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream)

## See also

- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [WebTransport over HTTP/3](https://datatracker.ietf.org/doc/html/draft-ietf-webtrans-http3/)
