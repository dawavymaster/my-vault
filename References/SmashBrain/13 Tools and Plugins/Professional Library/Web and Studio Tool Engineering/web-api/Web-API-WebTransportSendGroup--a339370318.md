---
title: MDN — WebTransportSendGroup
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendGroup
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7dafd35cb4b7b94ca992ff09a3f6393a07287e76cfe9d3a1c9d8c6b6d20ca408
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 265
---

# MDN — WebTransportSendGroup

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebTransport](Web-API-WebTransport--2880d15eec.md) · [WebTransport: createBidirectionalStream() method](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md) · [WebTransport: createSendGroup() method](Web-API-WebTransport-createSendGroup--6255be74c2.md) · [WebTransport: createUnidirectionalStream() method](Web-API-WebTransport-createUnidirectionalStream--0b05fcd3bf.md) · [WebTransportDatagramDuplexStream: createWritable() method](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md) · [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendGroup) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportsendgroup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportsendgroup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WebTransportSendGroup`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`WebTransportSendGroup`** interface of the [WebTransport API](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport%20API) represents a group of streams and datagrams, within which relative send priority is determined by the `sendOrder` value of each member.

`WebTransportSendGroup` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendGroup)

## Instance methods

- [getStats()](Web-API-WebTransportSendGroup-getStats--cf212c107d.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object containing statistics aggregated across all of the [WebTransportSendStream](Web-API-WebTransportSendStream--44466f5ab2.md) and [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) objects currently associated with this group.

## Description

Unlike for [WritableStream](Web-API-WritableStream--fdacad6a88.md) instances, for which the priority at which bytes are sent on different streams is implementation-dependent, a [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) or [WebTransportSendStream](Web-API-WebTransportSendStream--44466f5ab2.md) allows you to set the priority at which bytes will be sent on each instance relative to others in the same `sendGroup`.
A send group is created using the [createSendGroup()](Web-API-WebTransport-createSendGroup--6255be74c2.md) method, and the relative priority is defined by the `sendOrder` property of `WebTransportDatagramsWritable` or `WebTransportSendStream` instances.
Different groups are expected to be treated as equals for the purposes of bandwidth allocation — though the precise way bandwidth is divided between groups is implementation-defined.

A `WebTransportSendGroup` is created using the `createSendGroup()` method of the [WebTransport](Web-API-WebTransport--2880d15eec.md) interface.
You can then associate it with a `WebTransportDatagramsWritable` or `WebTransportSendStream` by:

- Passing it as the `sendGroup` option when the object is created — see [WebTransport.createUnidirectionalStream()](Web-API-WebTransport-createUnidirectionalStream--0b05fcd3bf.md), [WebTransport.createBidirectionalStream()](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md), and [WebTransportDatagramDuplexStream.createWritable()](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md).
- Setting the object's `sendGroup` property afterwards — see [WebTransportSendStream.sendGroup](Web-API-WebTransportSendStream-sendGroup--1e8c3975f5.md) and [WebTransportDatagramsWritable.sendGroup](Web-API-WebTransportDatagramsWritable-sendGroup--e01147524f.md).

## Examples

### Basic usage

The example below creates a send group, then associates a unidirectional stream and the connection's outgoing datagram stream with it, giving each a `sendOrder`.
Bytes on the datagram stream will be prioritized ahead of any bytes on the unidirectional stream, because they are both in the same `sendGroup` and the datagram stream has a higher `sendOrder`.

```js
const sendGroup = transport.createSendGroup();

const stream = await transport.createUnidirectionalStream({
  sendGroup,
  sendOrder: 1,
});

const datagrams = transport.datagrams.createWritable({
  sendGroup,
  sendOrder: 2,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendGroup)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendGroup)

## See also

- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
