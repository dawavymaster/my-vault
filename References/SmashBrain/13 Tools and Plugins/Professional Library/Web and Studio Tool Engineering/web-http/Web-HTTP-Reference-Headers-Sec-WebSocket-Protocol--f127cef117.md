---
title: MDN — Sec-WebSocket-Protocol header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Protocol
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6d68d2fd3367e46943e430b4825551a229d48a868c602c7d038a166370ade147
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 382
---

# MDN — Sec-WebSocket-Protocol header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebSocket: WebSocket() constructor](../web-api/Web-API-WebSocket-WebSocket--693f26b390.md) · [WebSocket API (WebSockets)](../web-api/Web-API-WebSockets_API--04504fba31.md) · [Writing WebSocket servers](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) · [Sec-WebSocket-Accept header](Web-HTTP-Reference-Headers-Sec-WebSocket-Accept--e04d56e6d2.md) · [Sec-WebSocket-Extensions header](Web-HTTP-Reference-Headers-Sec-WebSocket-Extensions--7c1501419b.md) · [Sec-WebSocket-Key header](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Protocol) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-websocket-protocol/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-websocket-protocol/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-WebSocket-Protocol`
- spec-urls: `https://datatracker.ietf.org/doc/html/rfc6455#section-11.3.4`

## Reference text

The HTTP **`Sec-WebSocket-Protocol`** [request](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) and [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) is used in the [WebSocket](../web-api/Web-API-WebSockets_API--04504fba31.md) opening [handshake](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) to negotiate a [sub-protocol](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) to use in the communication.
This can be a well understood protocol, such as SOAP or WAMP, or a custom protocol understood by the client and server.

In a request the header specifies one or more WebSocket sub-protocols that the web application would like to use, in order of preference.
These can be added as protocol values in multiple headers, or as comma separate values added to a single header.

In a response it specifies the sub-protocol selected by the server.
This must be the first sub-protocol that the server supports from the list provided in the request header.

The request header is automatically added and populated by the browser using values specified by the application in the [`protocols`](../web-api/Web-API-WebSocket-WebSocket--693f26b390.md) argument to the `WebSocket()`.
The sub-protocol selected by the server is made available to the web application in [WebSocket.protocol](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/protocol).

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
Sec-WebSocket-Protocol: <sub-protocols>
```

## Directives

- `<sub-protocols>`
  - : A comma-separated list of sub-protocol names, in the order of preference.
    The sub-protocols may be selected from the [IANA WebSocket Subprotocol Name Registry](https://www.iana.org/assignments/websocket/websocket.xml#subprotocol-name), or may be a custom name jointly understood by the client and the server.

    As a response header, this is a single sub-protocol that the server selected.

## Examples

### WebSocket opening handshake

The sub-protocol is specified in the original WebSocket [handshake request](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md).
The request below shows that the client prefers `soap`, but also supports `wamp`.

```http
GET /chat HTTP/1.1
Host: example.com:8000
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==
Sec-WebSocket-Version: 13
Sec-WebSocket-Protocol: soap, wamp
```

Specifying the protocols like this has the same effect:

```http
Sec-WebSocket-Protocol: soap
Sec-WebSocket-Protocol: wamp
```

The response from the server will include the `Sec-WebSocket-Protocol` header, selecting the first sub-protocol that it supports from the client's preferences.
Below that is shown as `soap`:

```http
HTTP/1.1 101 Switching Protocols
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=
Sec-WebSocket-Protocol: soap
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Protocol)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Protocol)

## See also

- [Sec-WebSocket-Accept](Web-HTTP-Reference-Headers-Sec-WebSocket-Accept--e04d56e6d2.md)
- [Sec-WebSocket-Key](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md)
- [Sec-WebSocket-Version](Web-HTTP-Reference-Headers-Sec-WebSocket-Version--9e97202cc7.md)
- [Sec-WebSocket-Extensions](Web-HTTP-Reference-Headers-Sec-WebSocket-Extensions--7c1501419b.md)
- [The WebSocket handshake](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) and [Subprotocols](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) in _Writing WebSocket servers_
