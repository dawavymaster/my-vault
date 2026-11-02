---
title: MDN — Upgrade header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8041f089bbcc594363bcc98ee486c14dddc947b58e376738d175f9b66f7ae497
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 411
---

# MDN — Upgrade header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Protocol upgrade mechanism](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md) · [Connection header](Web-HTTP-Reference-Headers-Connection--695b84850e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/upgrade/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/upgrade/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Upgrade`

## Reference text

The HTTP `Upgrade` [request](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) and [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) can be used to upgrade an already-established client/server connection to a different protocol (over the same transport protocol).
For example, it can be used by a client to upgrade a connection from HTTP/1.1 to HTTP/2, or an HTTP(S) connection to a WebSocket connection.

> [!WARNING]
> HTTP/2 explicitly disallows the use of this mechanism and header; it is specific to HTTP/1.1.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>
        [Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header),
        [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)
      </td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Upgrade: <protocol>[/<protocol_version>]
Upgrade: <protocol>[/<protocol_version>], …, <protocolN>[/<protocol_versionN>]
```

## Directives

- `<protocol>`
  - : Protocols are listed, comma-separated, in order of descending preference.
- `<protocol_version>` *[optional]*
  - : An optional protocol version may be provided prefixed with a `/` forward slash.

## Description

The `Upgrade` header field may be used by clients to invite a server to switch to one (or more) of the listed protocols, in descending preference order.
For example, the client might send a `GET` request as shown, listing the preferred protocols to switch to (in this case `example/1` and `foo/2`):

```http
GET /index.html HTTP/1.1
Host: www.example.com
Connection: upgrade
Upgrade: example/1, foo/2
```

> [!NOTE]
> The [Connection](Web-HTTP-Reference-Headers-Connection--695b84850e.md) header with type `upgrade` must _always_ be sent with the `Upgrade` header.

The server can ignore the request, for any reason, in which case it should respond as though the `Upgrade` header had not been sent (for example, with a [200 OK](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200%20OK)).
If the server will upgrade the connection, it must:

1. Send back a [101 Switching Protocols](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/101%20Switching%20Protocols) response status with an `Upgrade` header that specifies the protocol(s) being switched to. For example:

   ```http
   HTTP/1.1 101 Switching Protocols
   Upgrade: foo/2
   Connection: Upgrade
   ```

2. Send a response to the original request _using the new protocol_ (the server may only switch to a protocol with which it can complete the original request).

A server may also send the header as part of a [426](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/426) `Upgrade Required` response, to indicate that the server won't perform the request using the current protocol, but might do so if the protocol is changed. The client can then request a protocol change using the process above.

More detail and examples are provided in the topic [Protocol upgrade mechanism](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md).

## Examples

### Upgrade header with multiple protocols

The following request lists multiple protocols in descending preference:

```http
Connection: upgrade
Upgrade: HTTP/2.0, SHTTP/1.3, IRC/6.9, RTA/x11
```

### Upgrading to WebSocket

This is a common combination of headers to use to begin upgrading an HTTP connection to WebSockets.
See [Upgrading to a WebSocket connection](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md) for more information.

```http
Connection: Upgrade
Upgrade: websocket
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade)

## See also

- [Protocol upgrade mechanism](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md)
- [101 Switching Protocols](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/101%20Switching%20Protocols)
- [426 Upgrade Required](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/426%20Upgrade%20Required)
- [Connection](Web-HTTP-Reference-Headers-Connection--695b84850e.md)
