---
title: MDN — Sec-WebSocket-Version header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Version
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2cfb848b5208d3ea606150643be368acfcd55c71f8a2f6dbb9ea85b7725598a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 387
---

# MDN — Sec-WebSocket-Version header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebSocket](../web-api/Web-API-WebSocket--6fd54fcb38.md) · [WebSocket API (WebSockets)](../web-api/Web-API-WebSockets_API--04504fba31.md) · [Writing WebSocket servers](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) · [Sec-WebSocket-Accept header](Web-HTTP-Reference-Headers-Sec-WebSocket-Accept--e04d56e6d2.md) · [Sec-WebSocket-Extensions header](Web-HTTP-Reference-Headers-Sec-WebSocket-Extensions--7c1501419b.md) · [Sec-WebSocket-Key header](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Version) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-websocket-version/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-websocket-version/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-WebSocket-Version`
- spec-urls: `https://datatracker.ietf.org/doc/html/rfc6455#section-11.3.5`

## Reference text

The HTTP **Sec-WebSocket-Version** [request](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) and [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) is used in the [WebSocket](../web-api/Web-API-WebSockets_API--04504fba31.md) opening [handshake](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) to indicate the WebSocket protocol supported by the client, and the protocol versions supported by the server if it does _not_ support the version specified in the request.

The header can only appear once in a request, and specifies the WebSocket version that web application is using.
The current version of the protocol at time of writing is 13.
The header is automatically added to requests by user agents when a [WebSocket](../web-api/Web-API-WebSocket--6fd54fcb38.md) connection is established.

The server uses the version to determine if it can understand the protocol.
If the server doesn't support the version, or any header in the handshake is not understood or has an incorrect value, the server should send a response with status [400 Bad Request](Web-HTTP-Reference-Status-400--950499ac5d.md) and immediately close the socket.
It should also include `Sec-WebSocket-Version` in the `400` response, listing the versions that it does support.
The versions can be specified in individual headers, or as comma-separate values in a single header.

The header should not be sent in responses if the server understands the version specified by the client.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes (<code>Sec-</code> prefix)</td>
    </tr>
  </tbody>
</table>

## Syntax

Request

```http
Sec-WebSocket-Version: <version>
```

Response (on error only):

```http
Sec-WebSocket-Version: <server-supported-versions>
```

## Directives

- `<version>`
  - : The WebSocket protocol version the client wishes to use when communicating with the server.
    This number should be the most recent version possible listed in the [IANA WebSocket Version Number Registry](https://www.iana.org/assignments/websocket/websocket.xml#version-number).
    The most recent final version of the WebSocket protocol is version 13.
- `<server-supported-versions>`
  - : On error, a comma-delineated list of the WebSocket protocol versions supported by the server.
    The header is not sent in responses if `<version>` is supported.

## Examples

### WebSocket opening handshake

The version supported by the client is specified in the original `WebSocket` [handshake request](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md).
For the current protocol, the version is "13", as shown below.

```http
GET /chat HTTP/1.1
Host: example.com:8000
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==
Sec-WebSocket-Version: 13
```

If the server supports version 13 of the protocol, then `Sec-WebSocket-Version` will not appear in the response.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Version)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Version)

## See also

- [Sec-WebSocket-Accept](Web-HTTP-Reference-Headers-Sec-WebSocket-Accept--e04d56e6d2.md)
- [Sec-WebSocket-Key](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md)
- [Sec-WebSocket-Protocol](Web-HTTP-Reference-Headers-Sec-WebSocket-Protocol--f127cef117.md)
- [Sec-WebSocket-Extensions](Web-HTTP-Reference-Headers-Sec-WebSocket-Extensions--7c1501419b.md)
- [The WebSocket handshake](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) in _Writing WebSocket servers_
