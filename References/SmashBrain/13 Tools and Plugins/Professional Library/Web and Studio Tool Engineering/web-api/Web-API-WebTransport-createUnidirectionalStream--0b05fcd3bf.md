---
title: 'MDN — WebTransport: createUnidirectionalStream() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/createUnidirectionalStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 65fe324707a418722a86da62552bda204329ebd09d4bef0223e953ffe5bfa20e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 327
---

# MDN — WebTransport: createUnidirectionalStream() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [WebTransport](Web-API-WebTransport--2880d15eec.md) · [WebTransport: createBidirectionalStream() method](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md) · [WebTransport: datagrams property](Web-API-WebTransport-datagrams--628029f13b.md) · [WritableStream](Web-API-WritableStream--fdacad6a88.md) · [WritableStream: getWriter() method](Web-API-WritableStream-getWriter--b7955b8742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/createUnidirectionalStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport/createunidirectionalstream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport/createunidirectionalstream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebTransport.createUnidirectionalStream`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`createUnidirectionalStream()`** method of the [WebTransport](Web-API-WebTransport--2880d15eec.md) interface asynchronously opens a unidirectional stream.

The method returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a [WritableStream](Web-API-WritableStream--fdacad6a88.md) object, which can be used to reliably write data to the server.

<!-- Note, returns a `WebTransportSendStream` according to spec, but not yet implemented -->

"Reliable" means that transmission and order of data are guaranteed. This provides slower delivery (albeit faster than with WebSockets) than [datagrams](Web-API-WebTransport-datagrams--628029f13b.md), but is needed in situations where reliability and ordering are important, like chat applications.

The relative order in which queued bytes are emptied from created streams can be specified using the `sendOrder` option.
If set, queued bytes in streams with a higher send order are guaranteed to be sent before queued bytes for streams with a lower send order.
If the order number is not set then the order in which bytes are sent is implementation dependent.
Note however that even though bytes from higher send-order streams are sent first, they may not arrive first.

## Syntax

```js-nolint
createUnidirectionalStream()
createUnidirectionalStream(options)
```

### Parameters

- `options` *[optional]*
  - : An object that may have the following properties:
    - `sendOrder` *[optional]*
      - : An integer value specifying the send priority of this stream relative to other streams for which the value has been set.
        Queued bytes are sent first for streams that have a higher value.
        If not set, the send order depends on the implementation.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a `WebTransportSendStream` object (this is a [WritableStream](Web-API-WritableStream--fdacad6a88.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `createUnidirectionalStream()` is invoked while the WebTransport is closed or failed.

## Examples

Use the `createUnidirectionalStream()` method to get a reference to a [WritableStream](Web-API-WritableStream--fdacad6a88.md). From this you can [get a writer](Web-API-WritableStream-getWriter--b7955b8742.md) to allow data to be written to the stream and sent to the server.

Use the [close()](Web-API-WritableStreamDefaultWriter-close--8a58853f39.md) method of the resulting [WritableStreamDefaultWriter](Web-API-WritableStreamDefaultWriter--76210f6b40.md) to close the stream. The browser tries to send all pending data before actually closing the stream.

```js
async function writeData() {
  const stream = await transport.createUnidirectionalStream({
    sendOrder: "596996858",
  });
  const writer = stream.getWriter();
  const data1 = new Uint8Array([65, 66, 67]);
  const data2 = new Uint8Array([68, 69, 70]);
  writer.write(data1);
  writer.write(data2);

  try {
    await writer.close();
    console.log("All data has been sent.");
  } catch (error) {
    console.error(`An error occurred: ${error}`);
  }
}
```

You can also use [WritableStreamDefaultWriter.abort()](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/abort) to abruptly terminate the stream. When using `abort()`, the browser may discard any pending data that hasn't yet been sent.

```js
// …

const stream = await transport.createUnidirectionalStream();
const writer = stream.getWriter();

// …

writer.write(data1);
writer.write(data2);
await writer.abort();
// Not all the data may have been written.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/createUnidirectionalStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/createUnidirectionalStream)

## See also

- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
- [WebTransport.createBidirectionalStream()](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md)
- [WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets%20API)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [WebTransport over HTTP/3](https://datatracker.ietf.org/doc/html/draft-ietf-webtrans-http3/)
