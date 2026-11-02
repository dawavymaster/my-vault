---
title: MDN — WebTransport API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransport_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 95459d7b55d6b8df90252c21dfba4b7cabd9add5b3887ea231b39fb525c65dbe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1775
---

# MDN — WebTransport API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [QUIC](../glossary/Glossary-QUIC--1e772d48b2.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [WebTransport](Web-API-WebTransport--2880d15eec.md) · [WebTransport: WebTransport() constructor](Web-API-WebTransport-WebTransport--4ab3672670.md) · [WebTransport: createBidirectionalStream() method](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.WebTransport`

## Reference text

[MDN DefaultAPISidebar — WebTransport API](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport_API)*[secure context required]* *[worker availability: see upstream page]*

The **WebTransport API** provides a modern update to [WebSockets](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets%20API), transmitting data between client and server using [HTTP/3 Transport](https://datatracker.ietf.org/doc/html/draft-ietf-webtrans-http3/). WebTransport provides support for multiple streams, unidirectional streams, and out-of-order delivery. It enables reliable transport via [streams](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API) and unreliable transport via UDP-like datagrams.

## Concepts and usage

[HTTP/3](https://en.wikipedia.org/wiki/HTTP/3) was standardized in 2022, after several years of development.
It is based on the [QUIC](../glossary/Glossary-QUIC--1e772d48b2.md) protocol (itself based on UDP and standardized in 2021), and fixes several issues around the classic TCP protocol, on which HTTP and WebSockets are based.

These include:

- **[Head-of-line blocking](https://developer.mozilla.org/en-US/docs/Glossary/head%20of%20line%20blocking)**
  - : HTTP/2 allows multiplexing, so a single connection can stream multiple resources simultaneously. However, if a single resource fails, all other resources on that connection are held up until any missing packets are retransmitted. With QUIC, only the failing resource is affected.
- **Faster performance**
  - : QUIC is more performant than TCP in many ways. QUIC can handle security features by itself, rather than handing responsibility off to other protocols like TLS — meaning fewer round trips. And streams provide better transport efficiency than the older packet mechanism. That can make a significant difference, especially on high-latency networks.
- **Better network transitions**
  - : QUIC uses a unique connection ID to handle the source and destination of each request — to ensure that packets are delivered correctly. This ID can persist between different networks, meaning that, for example, a download can continue without getting interrupted if you switch from Wi-Fi to a mobile network. HTTP/2, on the other hand, uses IP addresses as identifiers, so network transitions can be problematic.
- **Unreliable transport**
  - : HTTP/3 supports unreliable data transmission via datagrams.

The WebTransport API provides low-level access to two-way communication via HTTP/3, taking advantage of the above benefits, and supporting both reliable and unreliable data transmission.

### Initial connection

To open a connection to an HTTP/3 server, you pass its URL to the [WebTransport()](Web-API-WebTransport-WebTransport--4ab3672670.md) constructor. Note that the scheme needs to be HTTPS, and the port number needs to be explicitly specified. Once the [WebTransport.ready](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/ready) promise fulfills, you can start using the connection.

```js
const url = "https://example.com:4999/wt";

async function initTransport(url) {
  // Initialize transport connection
  const transport = new WebTransport(url);

  // The connection can be used once ready fulfills
  await transport.ready;

  // …
}
```

### Server implementation

A WebTransport connection requires a supporting server. To establish a session, the client sends an extended `CONNECT` request with a `:protocol` pseudo-header identifying WebTransport. For browser clients, the request also includes an `Origin` header, which the server must verify before accepting the session. (This is automatically handled by the `WebTransport()` constructor.) The server accepts the session by sending a successful (2xx) response. The client and server can then exchange data using multiple bidirectional streams, unidirectional streams, and datagrams associated with that session.

The [WebTransport over HTTP/3 specification](https://datatracker.ietf.org/doc/draft-ietf-webtrans-http3/) describes the protocol and server requirements in more detail.

You should use a WebTransport library to handle the server-side protocol details. For example:

- **Go**: [`webtransport-go`](https://github.com/quic-go/webtransport-go)
- **Python**: [`aioquic`](https://github.com/aiortc/aioquic); see also [Google Chrome's WebTransport server example](https://github.com/GoogleChrome/samples/blob/gh-pages/webtransport/webtransport_server.py)
- **Rust**: [`wtransport`](https://github.com/BiagioFesta/wtransport)
- **Node.js**: [`@fails-components/webtransport`](https://github.com/fails-components/webtransport)
- **Deno**: [built-in WebTransport support](https://docs.deno.com/examples/web_transport/) (unstable)

For all our client examples, we'll provide minimal server examples using the Node.js `@fails-components/webtransport` package. Code written with other libraries or languages may look substantially different.

> [!NOTE]
> Server-side JavaScript examples will be marked with `// -- server.js --`. JavaScript examples without this comment are client-side code.

Here's an example server for the [initial connection](#initial_connection) example:

```js
// -- server.js --
import { randomBytes } from "node:crypto";
import { readFileSync } from "node:fs";
import { Http3Server } from "@fails-components/webtransport";

const allowedOrigin = "https://example.com";
const server = new Http3Server({
  host: "0.0.0.0",
  port: 4999,
  secret: randomBytes(32).toString("hex"),
  cert: readFileSync("certificate.pem", "utf8"),
  privKey: readFileSync("private-key.pem", "utf8"),
});

async function acceptRequest({ header }) {
  const path = header[":path"];
  if (path !== "/wt") {
    return { status: 404, path };
  }
  if (header.origin !== allowedOrigin) {
    return { status: 403, path };
  }
  return { status: 200, path };
}

server.setRequestCallback(acceptRequest);
const sessions = server.sessionStream("/wt");
server.startServer();
await server.ready;

async function handleSession(session) {
  // Add one of the server-side examples below here.
}

for await (const session of sessions) {
  session.closed.catch(console.error);
  session.ready.then(() => handleSession(session)).catch(console.error);
}
```

If you want to run the code, you need to replace all instances of `example.com` in both the client and server code with their actual respective endpoints. You also need to supply `certificate.pem` and `private-key.pem`, which contain a browser-trusted TLS certificate and its private key.

Unless stated otherwise, each server-side example below replaces the body of `handleSession()`. The `session` object represents one accepted client session.

### Closing the connection

You can respond to the connection closing by waiting for the [WebTransport.closed](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/closed) promise to fulfill. Errors returned by WebTransport operations are of type [WebTransportError](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportError), and contain additional data on top of the standard [DOMException](Web-API-DOMException--e2b088cb9e.md) set.

```js
async function closeTransport(transport) {
  // Respond to connection closing
  try {
    await transport.closed;
    console.log(`The HTTP/3 connection to ${url} closed gracefully.`);
  } catch (error) {
    console.error(`The HTTP/3 connection to ${url} closed due to ${error}.`);
  }
}
```

In `@fails-components/webtransport`, call `session.close()` to close the session:

```js
// -- server.js --
session.close({ closeCode: 0, reason: "Work complete" });
await session.closed;
```

The server may also indicate that it wants to drain the connection prior to closing, perhaps due to management of the underlying transport.
For example, in `@fails-components/webtransport`, this is done with `session.notifySessionDraining()`.
When this happens, the client should start closing streams, and create a new session if it needs to continue its work.
You can detect this using the [WebTransport.draining](Web-API-WebTransport-draining--d54bc7140b.md) promise, which fulfills once the server signals that the session is entering the draining state:

```js
async function watchForDraining(transport) {
  // Fulfills when the server signals that the session is draining
  await transport.draining;

  console.log("The session is draining: avoid opening new streams.");
}
```

### Negotiating an application protocol

A WebTransport server can support multiple applications, each using its own "custom" communication protocol.
To support this, the client can offer a list of candidate protocol names in preference order via the [`protocols`](Web-API-WebTransport-WebTransport--4ab3672670.md) option of the `WebTransport()` constructor.
The server can then choose to select one of these during connection establishment.

Once the [WebTransport.ready](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/ready) promise fulfills, the negotiated protocol (if any) is available via the [WebTransport.protocol](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/protocol) property.
This is the empty string if `protocols` was not used, or if the server did not select any of the offered protocols.
A server that supports none of the offered protocols may instead reject the connection outright, causing `ready` to reject.

```js
const url = "https://example.com:4999/wt";

async function initTransport(url) {
  const transport = new WebTransport(url, {
    protocols: ["chat", "file-transfer"],
  });

  try {
    await transport.ready;
    console.log(transport.protocol); // e.g. "chat", or "" if none was selected
    return transport;
  } catch (error) {
    console.error(`Connection failed: ${error}`);
  }
}
```

When the `@fails-components/webtransport` library parses the headers, it special cases `header["wt-available-protocols"]` and converts the value into an array. For example, you can replace `server.setRequestCallback(acceptRequest)` with the following to reject malformed values and select the first protocol supported by the server:

```js
// -- server.js --
const supportedProtocols = new Set(["chat", "file-transfer"]);

server.setRequestCallback(async (request) => {
  const response = await acceptRequest(request);
  if (response.status !== 200) {
    return response;
  }

  const offeredProtocols = request.header["wt-available-protocols"] ?? [];
  if (!Array.isArray(offeredProtocols)) {
    return { ...response, status: 400 };
  }
  const selectedProtocol = offeredProtocols.find((protocol) =>
    supportedProtocols.has(protocol),
  );
  return { ...response, selectedProtocol };
});
```

### Unreliable transmission via datagrams

"Unreliable" means that transmission of data is not guaranteed, nor is arrival in a specific order. This is fine in some situations and provides very fast delivery. For example, you might want to transmit regular game state updates where each message supersedes the last one that arrives, and order is not important.

Unreliable data transmission is handled via the [WebTransport.datagrams](Web-API-WebTransport-datagrams--628029f13b.md) property — this returns a [WebTransportDatagramDuplexStream](Web-API-WebTransportDatagramDuplexStream--ecb49ae508.md) object containing everything you need to send datagrams to the server, and receive them back.

The [WebTransportDatagramDuplexStream.writable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/writable) property returns a [WritableStream](Web-API-WritableStream--fdacad6a88.md) object that you can write data to using a writer, for transmission to the server:

```js
const writer = transport.datagrams.writable.getWriter();
const data1 = new Uint8Array([65, 66, 67]);
const data2 = new Uint8Array([68, 69, 70]);
writer.write(data1);
writer.write(data2);
```

In `@fails-components/webtransport`, read these datagrams from `session.datagrams.readable`:

```js
// -- server.js --
for await (const data of session.datagrams.readable) {
  console.log(data); // A Uint8Array sent by the client.
}
```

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

In `@fails-components/webtransport`, to send datagrams for this client code to read, obtain a writer:

```js
// -- server.js --
const writer = session.datagrams.createWritable().getWriter();
try {
  await writer.write(new Uint8Array([65, 66, 67]));
  await writer.write(new Uint8Array([68, 69, 70]));
} finally {
  writer.releaseLock();
}
```

### Reliable transmission via streams

"Reliable" means that transmission and order of data are guaranteed. That provides slower delivery (albeit faster than with WebSockets), and is needed in situations where reliability and ordering are important (such as chat applications, for example).

When using reliable transmission via streams you can also set the relative priority of different streams over the same transport.

### Unidirectional transmission

To open a unidirectional stream from a user agent, you use the [WebTransport.createUnidirectionalStream()](Web-API-WebTransport-createUnidirectionalStream--0b05fcd3bf.md) method to get a reference to a [WritableStream](Web-API-WritableStream--fdacad6a88.md). From this you can [get a writer](Web-API-WritableStream-getWriter--b7955b8742.md) to allow data to be written to the stream and sent to the server.

```js
async function writeData() {
  const stream = await transport.createUnidirectionalStream();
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

Note also the use of the [WritableStreamDefaultWriter.close()](Web-API-WritableStreamDefaultWriter-close--8a58853f39.md) method to close the stream once all data has been sent.

In `@fails-components/webtransport`, each item in `session.incomingUnidirectionalStreams` is a readable stream carrying data from the client. Start a separate reader for each stream so that a stream waiting for data does not prevent the server from accepting another:

```js
// -- server.js --
async function receiveStream(stream) {
  for await (const data of stream) {
    console.log(data); // A Uint8Array sent by the client.
  }
}

for await (const stream of session.incomingUnidirectionalStreams) {
  receiveStream(stream).catch(console.error);
}
```

If the server opens a unidirectional stream to transmit data to the client, this can be accessed on the client via the [WebTransport.incomingUnidirectionalStreams](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/incomingUnidirectionalStreams) property, which returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) of [WebTransportReceiveStream](Web-API-WebTransportReceiveStream--a593ba8921.md) objects. These can be used to read [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) instances sent by the server.

In this case, the first thing to do is set up a function to read a `WebTransportReceiveStream`. These objects inherit from the `ReadableStream` class, so can be used in just the same way:

```js
async function readData(receiveStream) {
  const reader = receiveStream.getReader();
  while (true) {
    const { done, value } = await reader.read();
    if (done) {
      break;
    }
    // value is a Uint8Array
    console.log(value);
  }
}
```

Next, call [WebTransport.incomingUnidirectionalStreams](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/incomingUnidirectionalStreams) and get a reference to the reader available on the `ReadableStream` it returns, and then use the reader to read the data from the server. Each chunk is a `WebTransportReceiveStream`, and we use the `readData()` set up earlier to read them:

```js
async function receiveUnidirectional() {
  const uds = transport.incomingUnidirectionalStreams;
  const reader = uds.getReader();
  while (true) {
    const { done, value } = await reader.read();
    if (done) {
      break;
    }
    // value is an instance of WebTransportReceiveStream
    await readData(value);
  }
}
```

In `@fails-components/webtransport`, to supply a stream for the client's `receiveUnidirectional()` and `readData()` functions, create a unidirectional stream and write to it:

```js
// -- server.js --
const stream = await session.createUnidirectionalStream();
const writer = stream.getWriter();
await writer.write(new Uint8Array([65, 66, 67]));
await writer.write(new Uint8Array([68, 69, 70]));
await writer.close();
```

#### Bidirectional transmission

To open a bidirectional stream from a user agent, you use the [WebTransport.createBidirectionalStream()](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md) method to get a reference to a [WebTransportBidirectionalStream](Web-API-WebTransportBidirectionalStream--f045bef05d.md).
This contains `readable` and `writable` properties returning references to `WebTransportReceiveStream` and `WebTransportSendStream` instances that can be used to read from and write to the server.

> [!NOTE]
> `WebTransportBidirectionalStream` is similar to [WebTransportDatagramDuplexStream](Web-API-WebTransportDatagramDuplexStream--ecb49ae508.md), except that in that interface the `readable` and `writable` properties are `ReadableStream` and `WritableStream` respectively.

```js
async function setUpBidirectional() {
  const stream = await transport.createBidirectionalStream();
  // stream is a WebTransportBidirectionalStream
  // stream.readable is a WebTransportReceiveStream
  const readable = stream.readable;
  // stream.writable is a WebTransportSendStream
  const writable = stream.writable;

  // …
  return stream;
}
```

Reading from the `WebTransportReceiveStream` can then be done as follows:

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
  await writer.write(data1);
  await writer.write(data2);
  await writer.close();
}
```

Run the client functions concurrently so that reading can proceed while writing:

```js
const stream = await setUpBidirectional();
await Promise.all([readData(stream.readable), writeData(stream.writable)]);
```

In `@fails-components/webtransport`, accept the client-created streams from `session.incomingBidirectionalStreams`. Each has a `readable` side for data from the client and a `writable` side for data to the client:

```js
// -- server.js --
for await (const stream of session.incomingBidirectionalStreams) {
  // Echo received bytes back to the client. Each stream is handled separately.
  stream.readable.pipeTo(stream.writable).catch(console.error);
}
```

This handler pairs with both functions: `pipeTo()` reads the bytes sent by `writeData()` and writes them back for `readData()`.

If the server opens a bidirectional stream to transmit data to and receive it from the client, this can be accessed via the [WebTransport.incomingBidirectionalStreams](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/incomingBidirectionalStreams) property, which returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) of `WebTransportBidirectionalStream` objects. Each one can be used to read and write [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) instances as shown above. However, as with the unidirectional example, you need an initial function to read the bidirectional stream in the first place:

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

To pair with `receiveBidirectional()`, the server creates a stream, sends data, and closes its sending side before reading the client's reply. Closing the sending side allows the client's `readData()` call to finish so that it can call `writeData()`:

```js
// -- server.js --
const stream = await session.createBidirectionalStream();
const writer = stream.writable.getWriter();
await writer.write(new Uint8Array([65, 66, 67]));
await writer.close();

for await (const data of stream.readable) {
  console.log(data); // The client's reply.
}
```

## Interfaces

- [WebTransport](Web-API-WebTransport--2880d15eec.md)
  - : Provides functionality to enable a user agent to connect to an HTTP/3 server, initiate reliable and unreliable transport in either or both directions, and close the connection once it is no longer needed.
- [WebTransportBidirectionalStream](Web-API-WebTransportBidirectionalStream--f045bef05d.md)
  - : Represents a bidirectional stream created by a server or a client that can be used for reliable transport. Provides access to a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) for reading incoming data, and a [WritableStream](Web-API-WritableStream--fdacad6a88.md) for writing outgoing data.
- [WebTransportDatagramDuplexStream](Web-API-WebTransportDatagramDuplexStream--ecb49ae508.md)
  - : Represents a duplex stream that can be used for unreliable transport of datagrams between client and server. Provides access to a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) for reading incoming datagrams, a [WritableStream](Web-API-WritableStream--fdacad6a88.md) for writing outgoing datagrams, and various settings and statistics related to the stream.
- [WebTransportError](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportError)
  - : Represents an error related to the WebTransport API, which can arise from server errors, network connection problems, or client-initiated abort operations (for example, arising from a [WritableStream.abort()](https://developer.mozilla.org/en-US/docs/Web/API/WritableStream/abort) call).
- [WebTransportReceiveStream](Web-API-WebTransportReceiveStream--a593ba8921.md)
  - : Provides streaming features for an incoming WebTransport unidirectional or bidirectional [WebTransport](Web-API-WebTransport--2880d15eec.md) stream.
- [WebTransportSendStream](Web-API-WebTransportSendStream--44466f5ab2.md)
  - : Provides streaming features for an outgoing WebTransport unidirectional or bidirectional [WebTransport](Web-API-WebTransport--2880d15eec.md) stream.

## Examples

For complete examples, see:

- [WebTransport over HTTP/3 client](https://googlechrome.github.io/samples/webtransport/client.html)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport_API)

## See also

- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
- [WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets%20API)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [WebTransport over HTTP/3](https://datatracker.ietf.org/doc/html/draft-ietf-webtrans-http3/)
