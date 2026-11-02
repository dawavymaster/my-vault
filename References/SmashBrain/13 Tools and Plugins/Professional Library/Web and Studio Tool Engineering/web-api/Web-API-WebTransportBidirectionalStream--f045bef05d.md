---
title: MDN — WebTransportBidirectionalStream
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransportBidirectionalStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 78a9bc6dca6c3027d258313eed3ffd81bc5270afed8dc7da01a825722eccf39c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 222
---

# MDN — WebTransportBidirectionalStream

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [WebTransport: createBidirectionalStream() method](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md) · [WebTransportReceiveStream](Web-API-WebTransportReceiveStream--a593ba8921.md) · [WebTransportSendStream](Web-API-WebTransportSendStream--44466f5ab2.md) · [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportBidirectionalStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportbidirectionalstream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportbidirectionalstream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WebTransportBidirectionalStream`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`WebTransportBidirectionalStream`** interface of the [WebTransport API](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport%20API) represents a bidirectional stream created by a server or a client that can be used for reliable transport. Provides access to a [WebTransportReceiveStream](Web-API-WebTransportReceiveStream--a593ba8921.md) for reading incoming data, and a [WebTransportSendStream](Web-API-WebTransportSendStream--44466f5ab2.md) for writing outgoing data.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportBidirectionalStream)

## Instance properties

- [readable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportBidirectionalStream/readable) *[read-only]*
  - : Returns a [WebTransportReceiveStream](Web-API-WebTransportReceiveStream--a593ba8921.md) instance that can be used to read incoming data.
- [writable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportBidirectionalStream/writable) *[read-only]*
  - : Returns a [WebTransportSendStream](Web-API-WebTransportSendStream--44466f5ab2.md) instance that can be used to write outgoing data.

## Examples

### Bidirectional transmission initiated by the user agent

To open a bidirectional stream from a user agent, you use the [WebTransport.createBidirectionalStream()](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md) method to get a reference to a `WebTransportBidirectionalStream`. The `readable` and `writable` properties return references to `WebTransportReceiveStream` and `WebTransportSendStream` instances.
These inherit from `ReadableStream` and `WritableStream` respectively, and can be used to read from and write to the server.

```js
async function setUpBidirectional() {
  const stream = await transport.createBidirectionalStream();
  // stream is a WebTransportBidirectionalStream
  // stream.readable is a WebTransportReceiveStream
  const readable = stream.readable;
  // stream.writable is a WebTransportSendStream
  const writable = stream.writable;

  // …
}
```

Reading from the `WebTransportReceiveStream` can be done in the same way as you would read a `ReadableStream`:

```js
async function readData(readable) {
  const reader = readable.getReader();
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

And writing to the `WebTransportSendStream` can be done like this:

```js
async function writeData(writable) {
  const writer = writable.getWriter();
  const data1 = new Uint8Array([65, 66, 67]);
  const data2 = new Uint8Array([68, 69, 70]);
  writer.write(data1);
  writer.write(data2);
}
```

### Bidirectional transmission initiated by the server

If the server opens a bidirectional stream to transmit data to and receive it from the client, this can be accessed via the [WebTransport.incomingBidirectionalStreams](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/incomingBidirectionalStreams) property, which returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) of `WebTransportBidirectionalStream` objects. Each one can be used to read and write [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) instances as shown above. However, you need an initial function to read the bidirectional stream in the first place:

```js
async function receiveBidirectional() {
  const bds = transport.incomingBidirectionalStreams;
  const reader = bds.getReader();
  while (true) {
    const { done, value } = await reader.read();
    if (done) {
      break;
    }
    // value is an instance of WebTransportBidirectionalStream
    await readData(value.readable);
    await writeData(value.writable);
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportBidirectionalStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportBidirectionalStream)

## See also

- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
- [WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets%20API)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [WebTransport over HTTP/3](https://datatracker.ietf.org/doc/html/draft-ietf-webtrans-http3/)
