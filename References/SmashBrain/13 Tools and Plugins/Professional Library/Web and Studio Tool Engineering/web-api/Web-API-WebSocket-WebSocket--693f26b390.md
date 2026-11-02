---
title: 'MDN — WebSocket: WebSocket() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/WebSocket
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9975a47683858b288679883011bdaff1a8ae637976d1915953f75bf73fd5bb48
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 502
---

# MDN — WebSocket: WebSocket() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [WebSocket](Web-API-WebSocket--6fd54fcb38.md) · [WebSocket: send() method](Web-API-WebSocket-send--02f6a463b2.md) · [Writing WebSocket servers](Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) · [Protocol upgrade mechanism](../web-http/Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md) · [Sec-WebSocket-Protocol header](../web-http/Web-HTTP-Reference-Headers-Sec-WebSocket-Protocol--f127cef117.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/WebSocket) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/websocket/websocket/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/websocket/websocket/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.WebSocket.WebSocket`

## Reference text

*[worker availability: see upstream page]*

The **`WebSocket()`** constructor returns a new [WebSocket](Web-API-WebSocket--6fd54fcb38.md) object and immediately attempts to establish a connection to the specified WebSocket URL.

## Syntax

```js-nolint
new WebSocket(url)
new WebSocket(url, protocols)
```

### Parameters

- `url`
  - : The URL of the target WebSocket server to connect to.
    The URL must use one of the following schemes: `ws`, `wss`, `http`, or `https`, and cannot include a [URL fragment](../web-uri/Web-URI-Reference-Fragment--4ebdbf920a.md).
    If a relative URL is provided, it is relative to the base URL of the calling script.

- `protocols` *[optional]*
  - : A single string or an array of strings representing the [sub-protocol(s)](Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) that the client would like to use, in order of preference.
    If it is omitted, an empty array is used by default, i.e., `[]`.

    A single server can implement multiple WebSocket sub-protocols, and handle different types of interactions depending on the specified value.
    Note however that only one sub-protocol can be selected per connection.

    The allowed values are those that can be specified in the [Sec-WebSocket-Protocol](../web-http/Web-HTTP-Reference-Headers-Sec-WebSocket-Protocol--f127cef117.md) HTTP header.
    These are values selected from the [IANA WebSocket Subprotocol Name Registry](https://www.iana.org/assignments/websocket/websocket.xml#subprotocol-name), such as `soap`, `wamp`, `ship` and so on, or may be a custom name jointly understood by the client and the server.

    > [!NOTE]
    > The connection is not established until the sub-protocol is negotiated with the server.
    > The selected protocol can then be read from [WebSocket.protocol](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/protocol): it will be the empty string if a connection cannot be established.

### Exceptions

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - parsing of [`url`](#url) fails
    - [`url`](#url) has a scheme other than `ws`, `wss`, `http`, or `https`
    - [`url`](#url) has a [fragment](../web-uri/Web-URI-Reference-Fragment--4ebdbf920a.md)
    - any of the values in [`protocols`](#protocols) occur more than once, or otherwise fail to match the requirements for elements that comprise the value of [`Sec-WebSocket-Protocol`](../web-http/Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md) fields as defined by the WebSocket Protocol specification

## Examples

The examples below show how you might connect to a `WebSocket`.

The code below shows how we can connect to a socket using a URL with the `wss` scheme:

```js
const wssWebSocket = new WebSocket("wss://websocket.example.org");
console.log(wssWebSocket.url); // 'wss://websocket.example.org'

// Do something with socket

wssWebSocket.close();
```

The code for connecting to an HTTPS URL is nearly the same.
Under the hood the browser resolves this to a "WSS" connection, so the [WebSocket.url](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/url) will have the scheme "wss:".

```js
const httpsWebSocket = new WebSocket("https://websocket.example.org");
console.log(httpsWebSocket.url); // 'wss://websocket.example.org'

// Do something with socket

httpsWebSocket.close();
```

We can also resolve relative URLs.
The absolute URL will depend on the base URL of the context in which it is called.

```js
relativeWebSocket = new WebSocket("/local/url");

// Do something with socket

relativeWebSocket.close();
```

The previous examples show how to _construct_ a `WebSocket`, but the connection is established asynchronously. Calling [send()](Web-API-WebSocket-send--02f6a463b2.md) before the [open](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/open_event) event fires throws an `InvalidStateError` exception, because [readyState](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/readyState) is still `CONNECTING`. If the connection cannot be established (for example, the server is unreachable or the handshake fails), an [error](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/error_event) event fires and is followed by a [close](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/close_event) event whose `wasClean` property is `false` — so every connection attempt ultimately ends with either an `open` event or a `close` event. The example below shows how to wait for the connection before sending, and how to handle the `error` and `close` events:

```js
// Create WebSocket connection.
const socket = new WebSocket("wss://websocket.example.org");

// Connection opened
socket.addEventListener("open", (event) => {
  socket.send("Hello Server!");
});

// Listen for messages
socket.addEventListener("message", (event) => {
  console.log("Message from server:", event.data);
});

// Handle errors
socket.addEventListener("error", (event) => {
  console.error("WebSocket error:", event);
});

// Handle disconnection
socket.addEventListener("close", (event) => {
  if (event.wasClean) {
    console.log(`Closed cleanly, code=${event.code}, reason=${event.reason}`);
  } else {
    console.log("Connection died");
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/WebSocket)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/WebSocket)

## See also

- [RFC 6455](https://www.rfc-editor.org/info/rfc6455/) (the WebSocket Protocol specification)
