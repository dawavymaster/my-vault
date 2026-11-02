---
title: MDN — WebTransportDatagramsWritable
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramsWritable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 21b325863c88f7c28c7fcc7a3a0e3aab3718540372e34a37fbea7be37bcbcb56
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 263
---

# MDN — WebTransportDatagramsWritable

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebTransport](Web-API-WebTransport--2880d15eec.md) · [WebTransport: datagrams property](Web-API-WebTransport-datagrams--628029f13b.md) · [WebTransportDatagramDuplexStream](Web-API-WebTransportDatagramDuplexStream--ecb49ae508.md) · [WebTransportDatagramDuplexStream: createWritable() method](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md) · [WebTransportDatagramsWritable: sendGroup property](Web-API-WebTransportDatagramsWritable-sendGroup--e01147524f.md) · [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramsWritable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportdatagramswritable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportdatagramswritable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WebTransportDatagramsWritable`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`WebTransportDatagramsWritable`** interface of the [WebTransport API](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport%20API) is a specialized [WritableStream](Web-API-WritableStream--fdacad6a88.md) that can be used to write outgoing datagrams to a [WebTransport](Web-API-WebTransport--2880d15eec.md) connection.

`WebTransportDatagramsWritable` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramsWritable)

## Instance properties

_Also inherits properties from its parent interface, [WritableStream](Web-API-WritableStream--fdacad6a88.md)._

- [WebTransportDatagramsWritable.sendGroup](Web-API-WebTransportDatagramsWritable-sendGroup--e01147524f.md)
  - : Gets or sets a [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md) that the stream's datagrams are grouped under for the purposes of `sendOrder` prioritization.
- [WebTransportDatagramsWritable.sendOrder](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramsWritable/sendOrder)
  - : Gets or sets an integer indicating the priority of this stream relative to other streams and datagrams in the same `sendGroup`.

## Instance methods

_Inherits methods from its parent interface, [WritableStream](Web-API-WritableStream--fdacad6a88.md)._

## Description

In addition to the functionality of a standard `WritableStream`, the `WebTransportDatagramsWritable` interface provides the `sendGroup` property that indicates the group of streams and datagrams that this stream belongs to, and the `sendOrder` property that indicates the relative priority of this stream within that group.
Within a group, bytes queued on higher-priority streams and datagrams are sent before any bytes from lower-priority ones.
Different groups are expected to be treated as equals for the purposes of bandwidth allocation — though the precise way bandwidth is divided between groups is implementation-defined.

Objects of this type are not constructed directly.
Instead, an instance is returned by the [createWritable()](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md) method of [WebTransportDatagramDuplexStream](Web-API-WebTransportDatagramDuplexStream--ecb49ae508.md), which can be accessed using the [WebTransport.datagrams](Web-API-WebTransport-datagrams--628029f13b.md) property.

The transmission is unreliable, meaning that even though you can define the priority order, there is no guarantee that every datagram will be sent, or that they will arrive in any particular order.

## Examples

See [createWritable()](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md) for an example showing how to create a `WebTransportDatagramsWritable` and use it to write outgoing datagrams.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramsWritable)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramsWritable)

## See also

- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
