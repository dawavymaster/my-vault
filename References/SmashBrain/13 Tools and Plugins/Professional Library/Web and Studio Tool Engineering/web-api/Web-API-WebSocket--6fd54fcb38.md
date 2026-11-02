---
title: MDN — WebSocket
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebSocket
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e072353201750c04822057982f5f4864751119bb6e6c137661048d5c767126cd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
---

# MDN — WebSocket

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Streams API concepts](Web-API-Streams_API-Concepts--1cad36b13f.md) · [WebSocket: WebSocket() constructor](Web-API-WebSocket-WebSocket--693f26b390.md) · [WebSocket: close() method](Web-API-WebSocket-close--bb87fa6f8a.md) · [WebSocket: send() method](Web-API-WebSocket-send--02f6a463b2.md) · [WebSocket API (WebSockets)](Web-API-WebSockets_API--04504fba31.md) · [Writing WebSocket client applications](Web-API-WebSockets_API-Writing_WebSocket_client_applications--4a885392be.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/websocket/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/websocket/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WebSocket`

## Reference text

*[worker availability: see upstream page]*

The `WebSocket` object provides the API for creating and managing a [WebSocket](Web-API-WebSockets_API--04504fba31.md) connection to a server, as well as for sending and receiving data on the connection.

To construct a `WebSocket`, use the [`WebSocket()`](Web-API-WebSocket-WebSocket--693f26b390.md) constructor.

> [!NOTE]
> The `WebSocket` API has no way to apply [backpressure](Web-API-Streams_API-Concepts--1cad36b13f.md), therefore when messages arrive faster than the application can process them, the application will either fill up the device's memory by buffering those messages, become unresponsive due to 100% CPU usage, or both. For an alternative that provides backpressure automatically, see [WebSocketStream](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket)

## Constructor

- [WebSocket()](Web-API-WebSocket-WebSocket--693f26b390.md)
  - : Returns a newly created `WebSocket` object.

## Instance properties

- [WebSocket.binaryType](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/binaryType)
  - : The binary data type used by the connection.
- [WebSocket.bufferedAmount](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/bufferedAmount) *[read-only]*
  - : The number of bytes of queued data.
- [WebSocket.extensions](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/extensions) *[read-only]*
  - : The extensions selected by the server.
- [WebSocket.protocol](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/protocol) *[read-only]*
  - : The sub-protocol selected by the server.
- [WebSocket.readyState](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/readyState) *[read-only]*
  - : The current state of the connection.
- [WebSocket.url](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/url) *[read-only]*
  - : The absolute URL of the WebSocket.

## Instance methods

- [WebSocket.close()](Web-API-WebSocket-close--bb87fa6f8a.md)
  - : Closes the connection.
- [WebSocket.send()](Web-API-WebSocket-send--02f6a463b2.md)
  - : Enqueues data to be transmitted.

## Events

Listen to these events using `addEventListener()` or by assigning an event listener to the `oneventname` property of this interface.

- [close](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/close_event)
  - : Fired when a connection with a `WebSocket` is closed.
    Also available via the `onclose` property
- [error](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/error_event)
  - : Fired when a connection with a `WebSocket` has been closed because of an error, such as when some data couldn't be sent.
    Also available via the `onerror` property.
- [message](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/message_event)
  - : Fired when data is received through a `WebSocket`.
    Also available via the `onmessage` property.
- [open](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/open_event)
  - : Fired when a connection with a `WebSocket` is opened.
    Also available via the `onopen` property.

## Examples

```js
// Create WebSocket connection.
const socket = new WebSocket("ws://localhost:8080");

// Connection opened
socket.addEventListener("open", (event) => {
  socket.send("Hello Server!");
});

// Listen for messages
socket.addEventListener("message", (event) => {
  console.log("Message from server ", event.data);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket)

## See also

- [Writing WebSocket client applications](Web-API-WebSockets_API-Writing_WebSocket_client_applications--4a885392be.md)
