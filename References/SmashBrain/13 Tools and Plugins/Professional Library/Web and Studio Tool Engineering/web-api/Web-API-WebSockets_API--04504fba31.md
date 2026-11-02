---
title: MDN — WebSocket API (WebSockets)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 410358ecb173826feff530338dddafe8924822c0cf2b4fa928f340666fa0bb28
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 922
---

# MDN — WebSocket API (WebSockets)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [MessageEvent](Web-API-MessageEvent--5a85075934.md) · [Server-sent events](Web-API-Server-sent_events--10884bcbe8.md) · [Streams API](Web-API-Streams_API--78e05f2d60.md) · [Streams API concepts](Web-API-Streams_API-Concepts--1cad36b13f.md) · [WebSocket](Web-API-WebSocket--6fd54fcb38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/websockets_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/websockets_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.WebSocket`

## Reference text

[MDN DefaultAPISidebar — WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)*[worker availability: see upstream page]*

The **WebSocket API** makes it possible to open a two-way interactive communication session between the user's browser and a server. With this API, you can send messages to a server and receive responses without having to poll the server for a reply.

The `WebSocket` interface doesn't support [backpressure](Web-API-Streams_API-Concepts--1cad36b13f.md). As a result, when messages arrive faster than the application can process them, it will either fill up the device's memory by buffering those messages, become unresponsive due to 100% CPU usage, or both. If backpressure is an issue, use the [WebTransport API](Web-API-WebTransport_API--07da2848ab.md) instead: it supports backpressure and many other features not supported by `WebSocket`, such as unidirectional streams, out-of-order delivery, and unreliable data transmission via datagrams. The [WebSocketStream](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream) interface is an earlier attempt to solve the backpressure issue, but it is non-standard and less well-supported than the Web Transport API.

> [!NOTE]
> If a page has an open WebSocket connection, the browser may not add it to the [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md). It's therefore good practice to close the connection when the user has finished with the page. See [working with the bfcache](Web-API-WebSockets_API-Writing_WebSocket_client_applications--4a885392be.md).

## Interfaces

- [`WebSocket`](Web-API-WebSocket--6fd54fcb38.md)
  - : The primary interface for connecting to a WebSocket server and then sending and receiving data on the connection.
- [`WebSocketStream`](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream) [Upstream template: non-standard_inline]
  - : Promise-based interface for connecting to a WebSocket server; uses [streams](Web-API-Streams_API--78e05f2d60.md) to send and receive data on the connection.
- [`CloseEvent`](https://developer.mozilla.org/en-US/docs/Web/API/CloseEvent)
  - : The event sent by the WebSocket object when the connection closes.
- [`MessageEvent`](Web-API-MessageEvent--5a85075934.md)
  - : The event sent by the WebSocket object when a message is received from the server.

## Related HTTP headers

The HTTP headers are used in the [WebSocket handshake](Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md):

- [Sec-WebSocket-Key](../web-http/Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md)
  - : An HTTP request header that contains a [nonce](https://developer.mozilla.org/en-US/docs/Glossary/Nonce) from the client.
    This is used in the [WebSocket opening handshake](Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) to verify that the client explicitly intends to open a WebSocket.
    It is added automatically by the browser.
- [Sec-WebSocket-Accept](../web-http/Web-HTTP-Reference-Headers-Sec-WebSocket-Accept--e04d56e6d2.md)
  - : An HTTP [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) used in the _WebSocket opening handshake_ to indicate that the server is willing to upgrade to a WebSocket connection.
    The value in the directive is calculated from the value of `Sec-WebSocket-Key` in the corresponding request.
- [Sec-WebSocket-Version](../web-http/Web-HTTP-Reference-Headers-Sec-WebSocket-Version--9e97202cc7.md)
  - : An HTTP header that in requests indicates the version of the WebSocket protocol understood by the client.
    In responses, it is sent only if the requested protocol version is not supported by the server, and lists the versions that the server supports.
- [Sec-WebSocket-Protocol](../web-http/Web-HTTP-Reference-Headers-Sec-WebSocket-Protocol--f127cef117.md)
  - : An HTTP header that in requests indicates the sub-protocols supported by the client in preferred order.
    In responses, it indicates the sub-protocol selected by the server from the client's preferences.
- [Sec-WebSocket-Extensions](../web-http/Web-HTTP-Reference-Headers-Sec-WebSocket-Extensions--7c1501419b.md)
  - : An HTTP header that in requests indicates the WebSocket extensions supported by the client in preferred order.
    In responses, it indicates the extension selected by the server from the client's preferences.

## Guides

- [Writing WebSocket client applications](Web-API-WebSockets_API-Writing_WebSocket_client_applications--4a885392be.md)
- [Writing WebSocket servers](Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md)
- [Writing a WebSocket server in C#](Web-API-WebSockets_API-Writing_WebSocket_server--c6d34ca517.md)
- [Writing a WebSocket server in Java](Web-API-WebSockets_API-Writing_a_WebSocket_server_in_Java--46c56a521f.md)
- [Writing a WebSocket server in JavaScript (Deno)](Web-API-WebSockets_API-Writing_a_WebSocket_server_in_JavaScript_D--a9a2be9814.md)
- [Using WebSocketStream to write a client](Web-API-WebSockets_API-Using_WebSocketStream--21ca61754d.md)

## Tools

- [AsyncAPI](https://www.asyncapi.com/): A specification for describing event-driven architectures based on protocols like WebSocket. You can use it to describe WebSocket-based APIs just as you would describe REST APIs with the OpenAPI specification. Learn [why you should consider using AsyncAPI with WebSocket](https://www.asyncapi.com/blog/websocket-part1) and [how to do so](https://www.asyncapi.com/blog/websocket-part2).
- [µWebSockets](https://github.com/uNetworking/uWebSockets): Highly scalable WebSocket server and client implementation for [C++11](https://isocpp.org/) and [Node.js](https://nodejs.org/).
- [Socket.IO](https://socket.io/): A long polling/WebSocket based third party transfer protocol for [Node.js](https://nodejs.org/).
- [SocketCluster](https://socketcluster.io/): A pub/sub WebSocket framework for [Node.js](https://nodejs.org/) with a focus on scalability.
- [WebSocket-Node](https://github.com/theturtle32/WebSocket-Node): A WebSocket server API implementation for [Node.js](https://nodejs.org/).
- [Total.js](https://www.totaljs.com/): Web application framework for [Node.js](https://nodejs.org/en) (Example: [WebSocket chat](https://github.com/totaljs/examples/tree/master/websocket))
- [SignalR](https://dotnet.microsoft.com/en-us/apps/aspnet/signalr): SignalR will use WebSockets under the covers when it's available, and gracefully fallback to other techniques and technologies when it isn't, while your application code stays the same.
- [Caddy](https://caddyserver.com/): A web server capable of proxying arbitrary commands (stdin/stdout) as a websocket.
- [ws](https://github.com/websockets/ws): a popular WebSocket client & server library for [Node.js](https://nodejs.org/en).
- [cowboy](https://github.com/ninenines/cowboy): Cowboy is a small, fast and modern HTTP server for Erlang/OTP with WebSocket support.
- [ZeroMQ](https://zeromq.org/): ZeroMQ is embeddable networking library that carries messages across in-process, IPC, TCP, UDP, TIPC, multicast and WebSocket.
- [WebSocket King](https://websocketking.com/): A client tool to help develop, test and work with WebSocket servers.
- [PHP WebSocket Server](https://github.com/napengam/phpWebSocketServer): Server written in PHP to handle connections via websockets `wss://` or `ws://` and normal sockets over `ssl://`, `tcp://`
- [Django Channels](https://channels.readthedocs.io/en/stable/index.html): Django library that adds support for WebSockets (and other protocols that require long-running asynchronous connections).
- [(Phoenix) Channels](https://phoenix.hexdocs.pm/channels.html): Scalable real-time communication using WebSocket in Elixir Phoenix framework.
- [Phoenix LiveView](https://github.com/phoenixframework/phoenix_live_view): Real-time interactive web experiences through WebSocket in Elixir Phoenix framework.
- [Flask-SocketIO](https://flask-socketio.readthedocs.io/en/latest/): gives Flask applications access to low latency bi-directional communications between the clients and the server.
- [Gorilla WebSocket](https://pkg.go.dev/github.com/gorilla/websocket): Gorilla WebSocket is a [Go](https://go.dev/) implementation of the WebSocket protocol.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)

## See also

- [RFC 6455 — The WebSocket Protocol](https://datatracker.ietf.org/doc/html/rfc6455)
- [WebSocket API Specification](https://websockets.spec.whatwg.org/)
- [Server-Sent Events](Web-API-Server-sent_events--10884bcbe8.md)
