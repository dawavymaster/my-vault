---
title: MDN — Keep-Alive header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Keep-Alive
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da71d274e5410f4b9facc2d815b9f0acef7128e88f5410c946178f8b82c47044
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 344
---

# MDN — Keep-Alive header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Connection management in HTTP/1.x](Web-HTTP-Guides-Connection_management_in_HTTP_1-x--0a257e172a.md) · [Connection header](Web-HTTP-Reference-Headers-Connection--695b84850e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Keep-Alive) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/keep-alive/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/keep-alive/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Keep-Alive`

## Reference text

The HTTP **`Keep-Alive`** [request](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) and [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) allows the sender to hint how a connection may be used in terms of a timeout and a maximum number of requests.

> [!NOTE]
> For `Keep-Alive` to have any effect, the message must also include a [Connection: keep-alive](Web-HTTP-Reference-Headers-Connection--695b84850e.md) header.

HTTP/1.0 closes the connection after each request/response interaction by default, so persistent connections in HTTP/1.0 must be explicitly negotiated.
Some clients and servers might wish to be compatible with previous approaches to persistent connections, and can do this with a `Connection: keep-alive` request header.
Additional parameters for the connection can be requested with the `Keep-Alive` header.

> [!WARNING]
> Connection-specific header fields such as [Connection](Web-HTTP-Reference-Headers-Connection--695b84850e.md) and `Keep-Alive` are prohibited in [HTTP/2](https://httpwg.org/specs/rfc9113.html#ConnectionSpecific) and [HTTP/3](https://httpwg.org/specs/rfc9114.html#header-formatting).
> Chrome and Firefox ignore them in HTTP/2 responses, but Safari conforms to the HTTP/2 specification requirements and does not load any response that contains them.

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
Keep-Alive: <parameters>
```

## Directives

- `<parameters>`
  - : A comma-separated list of parameters, each consisting of an identifier and a value separated by the equal sign (`=`).
    The following identifiers are possible:
    - `timeout`
      - : An integer that is the time in seconds that the host will allow an idle connection to remain open before it is closed.
        A connection is idle if no data is sent or received by a host. A host may keep an idle connection open for longer than `timeout` seconds, but the host should attempt to retain a connection for at least `timeout` seconds.
    - `max`
      - : An integer that is the maximum number of requests that can be sent on this connection before closing it.
        Unless `0`, this value is ignored for non-pipelined connections as another request will be sent in the next response.
        An HTTP pipeline can use it to limit the pipelining.

## Examples

A response containing a `Keep-Alive` header:

```http
HTTP/1.1 200 OK
Connection: Keep-Alive
Content-Encoding: gzip
Content-Type: text/html; charset=utf-8
Date: Thu, 11 Aug 2016 15:23:13 GMT
Keep-Alive: timeout=5, max=200
Last-Modified: Mon, 25 Jul 2016 04:32:39 GMT
Server: Apache

(body)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Keep-Alive)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Keep-Alive)

## See also

- [Connection](Web-HTTP-Reference-Headers-Connection--695b84850e.md)
- [Connection management in HTTP/1.x](Web-HTTP-Guides-Connection_management_in_HTTP_1-x--0a257e172a.md)
