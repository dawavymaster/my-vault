---
title: MDN — Sec-WebSocket-Accept header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Accept
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 38d6212fa82b7164a978c683bba1c58b0d68324a87fb27b635a084be13b4f0c2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — Sec-WebSocket-Accept header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [WebSocket API (WebSockets)](../web-api/Web-API-WebSockets_API--04504fba31.md) · [Writing WebSocket servers](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) · [Protocol upgrade mechanism](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md) · [Sec-WebSocket-Extensions header](Web-HTTP-Reference-Headers-Sec-WebSocket-Extensions--7c1501419b.md) · [Sec-WebSocket-Key header](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Accept) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-websocket-accept/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-websocket-accept/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-WebSocket-Accept`
- spec-urls: `https://datatracker.ietf.org/doc/html/rfc6455#section-11.3.3`

## Reference text

The HTTP **Sec-WebSocket-Accept** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) is used in the [WebSocket](../web-api/Web-API-WebSockets_API--04504fba31.md) opening [handshake](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) to indicate that the server is willing to upgrade to a WebSocket connection.

This header must appear no more than once in the response, and has a directive value that is calculated from the [Sec-WebSocket-Key](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md) request header sent in the corresponding request.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Sec-WebSocket-Accept: <hashed key>
```

## Directives

- `<hashed key>`
  - : If a [Sec-WebSocket-Key](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md) header was provided, the value of this header is computed by taking the value of the key, concatenating the string `258EAFA5-E914-47DA-95CA-C5AB0DC85B11`, and taking the [SHA-1](https://en.wikipedia.org/wiki/SHA-1) hash of that concatenated string — resulting in a 20-byte value.
    That value is then [base64](../glossary/Glossary-Base64--04edb03913.md) encoded to obtain the value of this property.

## Examples

### WebSocket opening handshake

The client will initiate a WebSocket handshake with a request like the following.
Note that this starts as an HTTP `GET` request (HTTP/1.1 or later) and includes the [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) header indicating the intent to upgrade to a WebSocket connection.
It also includes `Sec-WebSocket-Key`, which is used in the calculation of `Sec-WebSocket-Accept` to confirm the intent to upgrade the connection to a WebSocket connection.

```http
GET /chat HTTP/1.1
Host: example.com:8000
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==
Sec-WebSocket-Version: 13
```

The response from the server should include the `Sec-WebSocket-Accept` header with a value that is calculated from the `Sec-WebSocket-Key` header in the request, and confirms the intent to upgrade the connection to a WebSocket connection:

```http
HTTP/1.1 101 Switching Protocols
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Accept)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-WebSocket-Accept)

## See also

- [Sec-WebSocket-Key](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md)
- [Sec-WebSocket-Version](Web-HTTP-Reference-Headers-Sec-WebSocket-Version--9e97202cc7.md)
- [Sec-WebSocket-Protocol](Web-HTTP-Reference-Headers-Sec-WebSocket-Protocol--f127cef117.md)
- [Sec-WebSocket-Extensions](Web-HTTP-Reference-Headers-Sec-WebSocket-Extensions--7c1501419b.md)
- [The WebSocket handshake](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) in _Writing WebSocket servers_
- [HTTP Protocol upgrade mechanism](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md)
