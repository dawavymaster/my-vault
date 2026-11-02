---
title: MDN — WebTransportReceiveStream
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransportReceiveStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: af34b0035de2f78f0c37e904d763e0c69dd0c4ec1a5bb22a08364c3af635ac94
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — WebTransportReceiveStream

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) · [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md) · [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) · [WebTransport](Web-API-WebTransport--2880d15eec.md) · [WebTransportReceiveStream: getStats() method](Web-API-WebTransportReceiveStream-getStats--011ddddbcd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportReceiveStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportreceivestream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportreceivestream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WebTransportReceiveStream`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The `WebTransportReceiveStream` interface of the [WebTransport API](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport%20API) is a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) that can be used to read from an incoming unidirectional or bidirectional [WebTransport](Web-API-WebTransport--2880d15eec.md) stream.

The stream is a [readable byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) of [`Uint8Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md), and can be consumed using either a BYOB reader ([`ReadableStreamBYOBReader`](Web-API-ReadableStreamBYOBReader--4611438168.md)) or the default reader ([`ReadableStreamDefaultReader`](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md)).

Objects of this type are not constructed directly.
Instead they are obtained using the [`WebTransport.incomingUnidirectionalStream`](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/incomingUnidirectionalStreams) property.

`WebTransportReceiveStream` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportReceiveStream)

## Instance properties

_Inherits properties from its parent interface, [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)._

## Instance methods

_Also inherits properties from its parent interface, [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)._

- [WebTransportReceiveStream.getStats()](Web-API-WebTransportReceiveStream-getStats--011ddddbcd.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with statistics related to this stream.

## Examples

See [`WebTransport.incomingUnidirectionalStreams`](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/incomingUnidirectionalStreams) for an example of how to get a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) of `WebTransportReceiveStream` objects.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportReceiveStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportReceiveStream)

## See also

- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [WebTransport over HTTP/3](https://datatracker.ietf.org/doc/html/draft-ietf-webtrans-http3/)
