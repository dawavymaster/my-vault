---
title: MDN — Connection header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Connection
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e00f8812b4ab00de5af789a643f1dd503d3445ea7664f98f2db9c06508bb6059
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 321
---

# MDN — Connection header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Connection management in HTTP/1.x](Web-HTTP-Guides-Connection_management_in_HTTP_1-x--0a257e172a.md) · [Protocol upgrade mechanism](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md) · [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md) · [Keep-Alive header](Web-HTTP-Reference-Headers-Keep-Alive--f361189d3a.md) · [Proxy-Authenticate header](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md) · [Proxy-Authorization header](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Connection) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/connection/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/connection/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Connection`

## Reference text

The HTTP **`Connection`** header controls whether the network connection stays open after the current transaction finishes.
If the value sent is `keep-alive`, the connection is persistent and not closed, allowing subsequent requests to the same server on the same connection.

> [!WARNING]
> Connection-specific header fields such as `Connection` and [Keep-Alive](Web-HTTP-Reference-Headers-Keep-Alive--f361189d3a.md) are prohibited in [HTTP/2](https://httpwg.org/specs/rfc9113.html#ConnectionSpecific) and [HTTP/3](https://httpwg.org/specs/rfc9114.html#header-formatting).
> Chrome and Firefox ignore them in HTTP/2 responses, but Safari conforms to the HTTP/2 spec requirements and does not load any response that contains them.

All hop-by-hop headers, including the standard [hop-by-hop](Web-HTTP-Reference-Headers--37f11ec82c.md) headers ([Keep-Alive](Web-HTTP-Reference-Headers-Keep-Alive--f361189d3a.md), [Transfer-Encoding](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md), [TE](Web-HTTP-Reference-Headers-TE--84610e6a74.md), `Connection`, [Trailer](Web-HTTP-Reference-Headers-Trailer--d763087653.md), [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md), [Proxy-Authorization](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md), and [Proxy-Authenticate](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md)) must be listed in the `Connection` header, so that the first proxy knows it has to consume them and not forward them further.

The default value of `Connection` changed between HTTP/1.0 and HTTP/1.1.
Therefore, to ensure backwards compatibility, browsers often send `Connection: keep-alive` explicitly, even though it's the default in HTTP/1.1.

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
Connection: keep-alive
Connection: close
```

## Directives

- `close`
  - : Indicates that either the client or the server would like to close the connection.
    This is the default on HTTP/1.0 requests.
- any comma-separated list of HTTP headers (usually `keep-alive` only)
  - : Indicates that the client would like to keep the connection open. Keeping a connection open is the default on HTTP/1.1 requests.
    The list of headers are the name of the header to be removed by the first non-transparent proxy or cache in-between: these headers define the connection between the emitter and the first entity, not the destination node.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Connection)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Connection)

## See also

- [Connection management in HTTP/1.x](Web-HTTP-Guides-Connection_management_in_HTTP_1-x--0a257e172a.md)
- [Protocol upgrade mechanism](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md)
