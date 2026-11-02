---
title: MDN — WebTransport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5421063237fdad96001470e6b7821c9921bf99ffc68aa0b2ad9b2d9f6f47bc93
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 492
---

# MDN — WebTransport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [WebTransport: WebTransport() constructor](Web-API-WebTransport-WebTransport--4ab3672670.md) · [WebTransport: createBidirectionalStream() method](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md) · [WebTransport: createSendGroup() method](Web-API-WebTransport-createSendGroup--6255be74c2.md) · [WebTransport: createUnidirectionalStream() method](Web-API-WebTransport-createUnidirectionalStream--0b05fcd3bf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WebTransport`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`WebTransport`** interface of the [WebTransport API](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport%20API) provides functionality to enable a user agent to connect to an HTTP/3 server, initiate reliable and unreliable transport in either or both directions, and close the connection once it is no longer needed.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport)

## Constructor

- [WebTransport()](Web-API-WebTransport-WebTransport--4ab3672670.md)
  - : Creates a new `WebTransport` object instance.

## Static properties

- [supportsReliableOnly](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/supportsReliableOnly_static) *[read-only]*
  - : Returns a boolean value that indicates whether the browser supports WebTransport sessions over exclusively reliable transports.

## Instance properties

- [closed](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/closed) *[read-only]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the transport is closed.
- [datagrams](Web-API-WebTransport-datagrams--628029f13b.md) *[read-only]*
  - : Returns a [WebTransportDatagramDuplexStream](Web-API-WebTransportDatagramDuplexStream--ecb49ae508.md) instance that can be used to send and receive datagrams.
- [congestionControl](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/congestionControl) *[read-only]*
  - : Returns a string that indicates the application preference for either high throughput or low-latency when sending data.
- [draining](Web-API-WebTransport-draining--d54bc7140b.md) *[read-only]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the transport session starts draining.
- [incomingBidirectionalStreams](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/incomingBidirectionalStreams) *[read-only]*
  - : Represents one or more bidirectional streams opened by the server. Returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) of [WebTransportBidirectionalStream](Web-API-WebTransportBidirectionalStream--f045bef05d.md) objects. Each one can be used to read data from the server and write data back to it.
- [incomingUnidirectionalStreams](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/incomingUnidirectionalStreams) *[read-only]*
  - : Represents one or more unidirectional streams opened by the server. Returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) of [WebTransportReceiveStream](Web-API-WebTransportReceiveStream--a593ba8921.md) objects. Each one can be used to read data from the server.
- [protocol](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/protocol) *[read-only]*
  - : Returns a string representing the application-specific protocol selected by the server, or `""` if none has been selected.
    Client preferences for the protocol are passed to the constructor in the [`protocols`](Web-API-WebTransport-WebTransport--4ab3672670.md) constructor option.
- [ready](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/ready) *[read-only]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the transport is ready to use.
- [reliability](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/reliability) *[read-only]*
  - : Returns a string that indicates whether the connection supports reliable transports only, or whether it also supports unreliable transports (such as UDP).

## Instance methods

- [close()](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/close)
  - : Closes an ongoing WebTransport session.
- [createBidirectionalStream()](Web-API-WebTransport-createBidirectionalStream--ed9f6f11c3.md)
  - : Asynchronously opens a bidirectional stream ([WebTransportBidirectionalStream](Web-API-WebTransportBidirectionalStream--f045bef05d.md)) that can be used to read from and write to the server.
- [createSendGroup()](Web-API-WebTransport-createSendGroup--6255be74c2.md)
  - : Returns a [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md) that can be used to group together streams and datagrams so that their relative sending priority can be controlled as a set.
- [createUnidirectionalStream()](Web-API-WebTransport-createUnidirectionalStream--0b05fcd3bf.md)
  - : Asynchronously opens a unidirectional stream ([WritableStream](Web-API-WritableStream--fdacad6a88.md)) that can be used to write to the server.
- [exportKeyingMaterial()](Web-API-WebTransport-exportKeyingMaterial--219adea169.md) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with keying material derived from the TLS session underlying the connection.
- [getStats()](Web-API-WebTransport-getStats--f31669f214.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an object containing HTTP/3 connection statistics.

## Examples

The example code below shows how you'd connect to an HTTP/3 server by passing its URL to the [WebTransport()](Web-API-WebTransport-WebTransport--4ab3672670.md) constructor.
Note that the scheme needs to be HTTPS, and the port number needs to be explicitly specified.
Once the [WebTransport.ready](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/ready) promise fulfills, you can start using the connection.

```js
async function initTransport(url) {
  // Initialize transport connection
  const transport = new WebTransport(url);

  // The connection can be used once ready fulfills
  await transport.ready;
  return transport;
}
```

You can respond to the connection closing by waiting for the [WebTransport.closed](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/closed) promise to fulfill.
Errors returned by `WebTransport` operations are of type [WebTransportError](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportError), and contain additional data on top of the standard [DOMException](Web-API-DOMException--e2b088cb9e.md) set.

The `closeTransport()` method below shows a possible implementation.
Within a `try...catch` block it uses `await` to wait for the `closed` promise to fulfill or reject, and then reports whether or not the connection closed intentionally or due to error.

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

We might call the asynchronous functions above in their own asynchronous function, as shown below.

```js
// Use the transport
async function useTransport(url) {
  const transport = await initTransport(url);

  // Use the transport object to send and receive data
  // …

  // When done, close the transport
  await closeTransport(transport);
}

const url = "https://example.com:4999/wt";
useTransport(url);
```

For other example code, see the individual property and method pages.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport)

## See also

- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
- [WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets%20API)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [WebTransport over HTTP/3](https://datatracker.ietf.org/doc/html/draft-ietf-webtrans-http3/)
