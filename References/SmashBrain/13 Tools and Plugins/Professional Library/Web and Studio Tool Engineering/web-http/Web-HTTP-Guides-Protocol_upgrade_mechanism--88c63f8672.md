---
title: MDN — Protocol upgrade mechanism
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Protocol_upgrade_mechanism
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ddd256f299e16bd892982b4639187af126ebdbeafd4b4b67c72f0af5c188da28
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1200
---

# MDN — Protocol upgrade mechanism

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) · [HTTP/2](../glossary/Glossary-HTTP_2--1b29724c74.md) · [QUIC](../glossary/Glossary-QUIC--1e772d48b2.md) · [WebSocket](../web-api/Web-API-WebSocket--6fd54fcb38.md) · [WebSocket: WebSocket() constructor](../web-api/Web-API-WebSocket-WebSocket--693f26b390.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Protocol_upgrade_mechanism) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/protocol_upgrade_mechanism/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/protocol_upgrade_mechanism/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `['https://www.rfc-editor.org/info/rfc6455/', 'https://www.rfc-editor.org/info/rfc7230/', 'https://www.rfc-editor.org/info/rfc7540/']`

## Reference text

The [HTTP/1.1 protocol](Web-HTTP--b32a60486b.md) provides a special mechanism that can be used to upgrade an already established connection to a different protocol, using the [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) header field.

This mechanism is optional; it cannot be used to insist on a protocol change. Implementations can choose not to take advantage of an upgrade even if they support the new protocol, and in practice, this mechanism is used mostly to bootstrap a WebSockets connection.

Note also that HTTP/2 explicitly disallows the use of this mechanism; it is specific to HTTP/1.1.

## Upgrading HTTP/1.1 Connections

The [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) header field is used by clients to invite the server to switch to one of the listed protocols, in descending preference order.

Because `Upgrade` is a hop-by-hop header, it also needs to be listed in the [Connection](Web-HTTP-Reference-Headers-Connection--695b84850e.md) header field. This means that a typical request that includes Upgrade would look something like:

```http
GET /index.html HTTP/1.1
Host: www.example.com
Connection: upgrade
Upgrade: example/1, foo/2
```

Other headers may be required depending on the requested protocol; for example, [WebSocket](../web-api/Web-API-WebSocket--6fd54fcb38.md) upgrades allow additional headers to configure details about the WebSocket connection as well as to offer a degree of security in opening the connection. See [Upgrading to a WebSocket connection](#upgrading_to_a_websocket_connection) for more details.

If the server decides to upgrade the connection, it sends back a [101 Switching Protocols](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/101%20Switching%20Protocols) response status with an Upgrade header that specifies the protocol(s) being switched to. If it does not (or cannot) upgrade the connection, it ignores the `Upgrade` header and sends back a regular response (for example, a [200 OK](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200%20OK)).

Right after sending the `101` status code, the server can begin speaking the new protocol, performing any additional protocol-specific handshakes as necessary. Effectively, the connection becomes a two-way pipe as soon as the upgraded response is complete, and the request that initiated the upgrade can be completed over the new protocol.

## Common uses for this mechanism

Here we look at the most common use cases for the [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) header.

### Upgrading to a WebSocket connection

By far, the most common use case for upgrading an HTTP connection is to use WebSockets, which are always implemented by upgrading an HTTP or HTTPS connection. Keep in mind that if you're opening a new connection using the [WebSocket API](../web-api/Web-API-WebSocket--6fd54fcb38.md), or any library that does WebSockets, most or all of this is done for you. For example, opening a WebSocket connection is a single method:

```js
webSocket = new WebSocket("ws://destination.server.ext", "optionalProtocol");
```

The [WebSocket()](../web-api/Web-API-WebSocket-WebSocket--693f26b390.md) constructor does all the work of creating an initial HTTP/1.1 connection then handling the handshaking and upgrade process for you.

> [!NOTE]
> You can also use the `"wss://"` URL scheme to open a secure WebSocket connection.

If you need to create a WebSocket connection from scratch, you'll have to handle the handshaking process yourself. After creating the initial HTTP/1.1 session, you need to request the upgrade by adding to a standard request the [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) and [Connection](Web-HTTP-Reference-Headers-Connection--695b84850e.md) headers, as follows:

```http
Connection: Upgrade
Upgrade: websocket
```

### WebSocket-specific headers

The following headers are involved in the WebSocket upgrade process. Other than the [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) and [Connection](Web-HTTP-Reference-Headers-Connection--695b84850e.md) headers, the rest are generally optional or handled for you by the browser and server when they're talking to each other.

#### [Sec-WebSocket-Extensions](Web-HTTP-Reference-Headers-Sec-WebSocket-Extensions--7c1501419b.md)

Specifies one or more protocol-level WebSocket extensions to ask the server to use. Using more than one `Sec-WebSocket-Extension` header in a request is permitted; the result is the same as if you included all of the listed extensions in one such header.

```http
Sec-WebSocket-Extensions: extensions
```

- `extensions`
  - : A comma-separated list of extensions to request (or agree to support). These should be selected from the [IANA WebSocket Extension Name Registry](https://www.iana.org/assignments/websocket/websocket.xml#extension-name). Extensions which take parameters do so by using semicolon delineation.

For example, this header indicates two custom extensions: `superspeed` and `colormode` (which additionally has the parameter `depth=16`):

```http
Sec-WebSocket-Extensions: superspeed, colormode; depth=16
```

#### [Sec-WebSocket-Key](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md)

Provides information to the server which is needed in order to confirm that the client is entitled to request an upgrade to WebSocket. This header can be used when insecure (HTTP) clients wish to upgrade, in order to offer some degree of protection against abuse. The value of the key is computed using an algorithm defined in the WebSocket specification, so this _does not provide security_. Instead, it helps to prevent non-WebSocket clients from inadvertently, or through misuse, requesting a WebSocket connection. In essence, then, this key confirms that "Yes, I really mean to open a WebSocket connection."

This header is automatically added by clients that choose to use it; it cannot be added using the [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) or [XMLHttpRequest.setRequestHeader()](../web-api/Web-API-XMLHttpRequest-setRequestHeader--ce32961a15.md) methods.

```http
Sec-WebSocket-Key: key
```

- `key`
  - : The key for this request to upgrade. The client adds this if it wishes to do so, and the server will include in the response a key of its own, which the client will validate before delivering the upgrade response to you.

The server's response's [Sec-WebSocket-Accept](Web-HTTP-Reference-Headers-Sec-WebSocket-Accept--e04d56e6d2.md) header will have a value computed based upon the specified `key`.

#### [Sec-WebSocket-Protocol](Web-HTTP-Reference-Headers-Sec-WebSocket-Protocol--f127cef117.md)

The `Sec-WebSocket-Protocol` header specifies one or more WebSocket protocols that you wish to use, in order of preference. The first one that is supported by the server will be selected and returned by the server in a `Sec-WebSocket-Protocol` header included in the response. You can use this more than once in the header, as well; the result is the same as if you used a comma-delineated list of subprotocol identifiers in a single header.

```http
Sec-WebSocket-Protocol: subprotocols
```

- `subprotocols`
  - : A comma-separated list of subprotocol names, in the order of preference. The subprotocols may be selected from the [IANA WebSocket Subprotocol Name Registry](https://www.iana.org/assignments/websocket/websocket.xml#subprotocol-name) or may be a custom name jointly understood by the client and the server.

#### [Sec-WebSocket-Version](Web-HTTP-Reference-Headers-Sec-WebSocket-Version--9e97202cc7.md)

##### Request header

Specifies the WebSocket protocol version the client wishes to use, so the server can confirm whether or not that version is supported on its end.

```http
Sec-WebSocket-Version: version
```

- `version`
  - : The WebSocket protocol version the client wishes to use when communicating with the server. This number should be the most recent version possible listed in the [IANA WebSocket Version Number Registry](https://www.iana.org/assignments/websocket/websocket.xml#version-number). The most recent final version of the WebSocket protocol is version 13.

##### Response header

If the server can't communicate using the specified version of the WebSocket protocol, it will respond with an error (such as 426 Upgrade Required) that includes in its headers a `Sec-WebSocket-Version` header with a comma-separated list of the supported protocol versions. If the server does support the requested protocol version, no `Sec-WebSocket-Version` header is included in the response.

```http
Sec-WebSocket-Version: supportedVersions
```

- `supportedVersions`
  - : A comma-delineated list of the WebSocket protocol versions supported by the server.

### Response-only headers

The response from the server may include these.

#### [Sec-WebSocket-Accept](Web-HTTP-Reference-Headers-Sec-WebSocket-Accept--e04d56e6d2.md)

Included in the response message from the server during the opening handshake process when the server is willing to initiate a WebSocket connection. It will appear no more than once in the response headers.

```http
Sec-WebSocket-Accept: hash
```

- `hash`
  - : If a [Sec-WebSocket-Key](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md) header was provided, the value of this header is computed by taking the value of the key, concatenating the string "258EAFA5-E914-47DA-95CA-C5AB0DC85B11" to it, taking the [SHA-1](https://en.wikipedia.org/wiki/SHA-1) hash of that concatenated string, resulting in a 20-byte value. That value is then [base64](../glossary/Glossary-Base64--04edb03913.md) encoded to obtain the value of this property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Protocol_upgrade_mechanism)

## See also

- [WebSocket API](../web-api/Web-API-WebSocket--6fd54fcb38.md)
- [Evolution of HTTP](Web-HTTP-Guides-Evolution_of_HTTP--172d46ef93.md)
- Glossary terms:
  - [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md)
  - [HTTP/2](../glossary/Glossary-HTTP_2--1b29724c74.md)
  - [QUIC](../glossary/Glossary-QUIC--1e772d48b2.md)
