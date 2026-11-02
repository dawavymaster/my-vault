---
title: 'MDN — WebTransport: createSendGroup() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/createSendGroup
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7cfcb273658327afa85525df7aa9374cd2b25aff95ff6345a889f1beb50c90ec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — WebTransport: createSendGroup() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [WebTransport](Web-API-WebTransport--2880d15eec.md) · [WebTransport: createBidirectionalStream() method](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md) · [WebTransport: createUnidirectionalStream() method](Web-API-WebTransport-createUnidirectionalStream--0b05fcd3bf.md) · [WebTransportDatagramDuplexStream: createWritable() method](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md) · [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/createSendGroup) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport/createsendgroup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport/createsendgroup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebTransport.createSendGroup`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`createSendGroup()`** method of the [WebTransport](Web-API-WebTransport--2880d15eec.md) interface creates and returns a [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md).

## Syntax

```js-nolint
createSendGroup()
```

### Parameters

None.

### Return value

A [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md) object.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the transport's state is `"closed"` or `"failed"`.

## Description

The **`createSendGroup()`** method creates a new `WebTransportSendGroup` associated with the `WebTransport` object on which it is called.

The `WebTransportSendGroup` object is used to group streams and/or datagrams created on the same `WebTransport`, to control their relative priority for sending queued bytes.
Within the same group, bytes on higher-priority streams and datagrams are sent before bytes from lower-priority ones.

The returned `WebTransportSendGroup` is not initially associated with any streams or datagrams.
You can associate it with a [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) or [WebTransportSendStream](Web-API-WebTransportSendStream--44466f5ab2.md) object in a couple of different ways:

- By passing it as the `sendGroup` option when the object is created — see [WebTransport.createUnidirectionalStream()](Web-API-WebTransport-createUnidirectionalStream--0b05fcd3bf.md), [WebTransport.createBidirectionalStream()](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md), and [WebTransportDatagramDuplexStream.createWritable()](Web-API-WebTransportDatagramDuplexStream-createWritable--4729721612.md).
- By setting the object's `sendGroup` property afterwards — see [WebTransportSendStream.sendGroup](Web-API-WebTransportSendStream-sendGroup--1e8c3975f5.md) and [WebTransportDatagramsWritable.sendGroup](Web-API-WebTransportDatagramsWritable-sendGroup--e01147524f.md).

Different groups are expected to be treated as equals for the purposes of bandwidth allocation — though the precise way bandwidth is divided between groups is implementation-defined.

## Examples

### Basic usage

This example creates a send group, then associates a unidirectional stream and the connection's outgoing datagram stream with it, giving each a `sendOrder` that defines their relative priority.

```js
const sendGroup = transport.createSendGroup();

const stream = await transport.createUnidirectionalStream({
  sendGroup,
  sendOrder: 1,
});

// Higher sendOrder: queued bytes on this stream are sent first
const datagrams = transport.datagrams.createWritable({
  sendGroup,
  sendOrder: 2,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/createSendGroup)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/createSendGroup)

## See also

- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
