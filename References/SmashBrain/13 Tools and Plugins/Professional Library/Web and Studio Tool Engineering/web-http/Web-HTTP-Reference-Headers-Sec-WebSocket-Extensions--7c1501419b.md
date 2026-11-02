---
title: MDN — Sec-WebSocket-Extensions header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Extensions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 69d5d88cb1073c92de9042a6378f2b00e7935de91d70fa7f27b94ac48802d4e2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 329
---

# MDN — Sec-WebSocket-Extensions header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebSocket API (WebSockets)](../web-api/Web-API-WebSockets_API--04504fba31.md) · [Writing WebSocket servers](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) · [Sec-WebSocket-Accept header](Web-HTTP-Reference-Headers-Sec-WebSocket-Accept--e04d56e6d2.md) · [Sec-WebSocket-Key header](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md) · [Sec-WebSocket-Protocol header](Web-HTTP-Reference-Headers-Sec-WebSocket-Protocol--f127cef117.md) · [Sec-WebSocket-Version header](Web-HTTP-Reference-Headers-Sec-WebSocket-Version--9e97202cc7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Extensions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-websocket-extensions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-websocket-extensions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-WebSocket-Extensions`
- spec-urls: `https://datatracker.ietf.org/doc/html/rfc6455#section-11.3.2`

## Reference text

The HTTP **Sec-WebSocket-Extensions** [request](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) and [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) is used in the [WebSocket](../web-api/Web-API-WebSockets_API--04504fba31.md) opening [handshake](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) to negotiate a protocol extension used by the client and server.

In a request the header specifies one or more extensions that the web application would like to use, in order of preference.
These can be added as in multiple headers, or as comma separated values added to a single header.
Each extension can also have one or more parameters — these are semicolon-separated values listed after the extension.

In a response the header can only appear once, where it specifies the extension selected by the server from the client's preferences.
This value must be the first extension that the server supports from the list provided in the request header.

The request header is automatically added by the browser based on its own capabilities, and does not depend on parameters passed to the constructor when the `WebSocket` is created.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header), [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes (<code>Sec-</code> prefix)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Sec-WebSocket-Extensions: <extensions>
```

## Directives

- `<extensions>`
  - : A comma-separated list of extensions to request (or for the server to agree to support).
    These are commonly selected from the [IANA WebSocket Extension Name Registry](https://www.iana.org/assignments/websocket/websocket.xml#extension-name) (custom extensions may also be used).
    Extensions which take parameters delineate them with semicolons.

## Examples

### WebSocket opening handshake

The HTTP request below shows the opening handshake where a client supports the `permessage-deflate` extension (with `client_max_window_bits` parameter), and the `bbf-usp-protocol` extension.

```http
GET /chat HTTP/1.1
Host: example.com:8000
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==
Sec-WebSocket-Version: 13
Sec-WebSocket-Extensions: permessage-deflate; client_max_window_bits, bbf-usp-protocol
```

The request below with separate headers for each extension is equivalent:

```http
GET /chat HTTP/1.1
Host: example.com:8000
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==
Sec-WebSocket-Version: 13
Sec-WebSocket-Extensions: permessage-deflate; client_max_window_bits
Sec-WebSocket-Extensions: bbf-usp-protocol
```

The response below might be sent from a server to indicate that it will support the `permessage-deflate` extension:

```http
HTTP/1.1 101 Switching Protocols
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=
Sec-WebSocket-Extensions: permessage-deflate
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Extensions)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Extensions)

## See also

- [Sec-WebSocket-Accept](Web-HTTP-Reference-Headers-Sec-WebSocket-Accept--e04d56e6d2.md)
- [Sec-WebSocket-Key](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md)
- [Sec-WebSocket-Version](Web-HTTP-Reference-Headers-Sec-WebSocket-Version--9e97202cc7.md)
- [Sec-WebSocket-Protocol](Web-HTTP-Reference-Headers-Sec-WebSocket-Protocol--f127cef117.md)
- [The WebSocket handshake](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) and [Subprotocols](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) in _Writing WebSocket servers_
