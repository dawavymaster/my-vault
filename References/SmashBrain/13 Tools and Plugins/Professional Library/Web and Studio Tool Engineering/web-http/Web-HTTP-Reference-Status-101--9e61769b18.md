---
title: MDN — 101 Switching Protocols
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/101
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c6087d4ebe9ff8a9053770e964ea2ac8381e1e674f0c00e157cc054943b2706d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — 101 Switching Protocols

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebSocket API (WebSockets)](../web-api/Web-API-WebSockets_API--04504fba31.md) · [Protocol upgrade mechanism](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md) · [Connection header](Web-HTTP-Reference-Headers-Connection--695b84850e.md) · [Upgrade header](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/101) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/101/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/101/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://httpwg.org/specs/rfc9110.html#status.101`

## Reference text

The HTTP **`101 Switching Protocols`** [informational response](Web-HTTP-Reference-Status--c471266999.md) status code indicates the protocol that a server has switched to.
The protocol is specified in the [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) request header received from a client.

The server includes an [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) header in this response to indicate the protocol it has agreed to switch to.
The process is described in detail in the [Protocol upgrade mechanism](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md) guide.

## Status

```http
101 Switching Protocols
```

## Examples

### Switching protocols to WebSockets

The following example shows how switching protocols might be used with [WebSockets](../web-api/Web-API-WebSockets_API--04504fba31.md).
A client sends a [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) HTTP request with an [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) header which must also be listed in the [Connection](Web-HTTP-Reference-Headers-Connection--695b84850e.md) header.
The server agrees to switch protocols, returning a 101 response meaning the connection has switched from HTTP to WebSocket.
At this point, the client and server can now start exchanging WebSocket data.
Information about how to set `Sec-WebSocket-*` headers for handshake negotiation can be found in [WebSocket-specific headers](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md).

```http
GET /notifications HTTP/1.1
Host: example.com
Upgrade: websocket
Connection: Upgrade
```

```http
HTTP/1.1 101 Switching Protocols
Upgrade: websocket
Connection: Upgrade
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/101)

## See also

- [Protocol upgrade mechanism](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md)
- [WebSockets](../web-api/Web-API-WebSockets_API--04504fba31.md)
- [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md)
- [426 Upgrade Required](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/426)
