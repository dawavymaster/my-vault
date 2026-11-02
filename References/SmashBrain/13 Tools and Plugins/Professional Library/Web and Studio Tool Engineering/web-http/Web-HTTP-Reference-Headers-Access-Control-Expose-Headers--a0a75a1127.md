---
title: MDN — Access-Control-Expose-Headers header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Expose-Headers
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 680e501451b6cd32c1a4b4e5e681b04599a5a5b9cde0df420ce05a9de2120b45
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — Access-Control-Expose-Headers header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using HTTP cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md) · [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md) · [Access-Control-Allow-Headers header](Web-HTTP-Reference-Headers-Access-Control-Allow-Headers--a9125fc65f.md) · [Access-Control-Allow-Origin header](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) · [Cache-Control header](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) · [Content-Language header](Web-HTTP-Reference-Headers-Content-Language--3ea3298af8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Expose-Headers) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/access-control-expose-headers/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/access-control-expose-headers/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Access-Control-Expose-Headers`

## Reference text

The HTTP **`Access-Control-Expose-Headers`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) allows a server to indicate which response headers should be made available to scripts running in the browser in response to a cross-origin request.

Only the [CORS-safelisted response headers](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20response%20header) are exposed by default. For clients to be able to access other headers, the server must list them using the `Access-Control-Expose-Headers` header.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Access-Control-Expose-Headers: [<header-name>[, <header-name>]*]
Access-Control-Expose-Headers: *
```

## Directives

- `<header-name>`
  - : A list of zero or more comma-separated [header names](Web-HTTP-Reference-Headers--37f11ec82c.md) that clients are allowed to access from a response.
    These are _in addition_ to the [CORS-safelisted response headers](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20response%20header).
- `*` (wildcard)
  - : Any header.
    The value `*` only counts as a special wildcard value for requests without credentials (requests without [HTTP cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md) or HTTP authentication information).
    In requests with credentials, it is treated as the literal header name `*`.

## Examples

The [CORS-safelisted response headers](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20response%20header) are: [Cache-Control](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md), [Content-Language](Web-HTTP-Reference-Headers-Content-Language--3ea3298af8.md), [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length), [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md), [Expires](Web-HTTP-Reference-Headers-Expires--effa2fe171.md), [Last-Modified](Web-HTTP-Reference-Headers-Last-Modified--3ce5372a86.md), [Pragma](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Pragma). To expose a non-CORS-safelisted response header, you can specify:

```http
Access-Control-Expose-Headers: Content-Encoding
```

To additionally expose a custom header, like `Kuma-Revision`, you can specify multiple headers separated by a comma:

```http
Access-Control-Expose-Headers: Content-Encoding, Kuma-Revision
```

For requests without credentials, a server can also respond with a wildcard value:

```http
Access-Control-Expose-Headers: *
```

A server can also respond with the `*` value for requests with credentials, but in this case it would refer to a header named `*`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Expose-Headers)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Expose-Headers)

## See also

- [Access-Control-Allow-Headers](Web-HTTP-Reference-Headers-Access-Control-Allow-Headers--a9125fc65f.md)
- [Access-Control-Allow-Origin](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md)
