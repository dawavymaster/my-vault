---
title: MDN — 431 Request Header Fields Too Large
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/431
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 55e5ae6d9e5cad010bdecb1b3bac8dbfa8aa8e9e90e9224f6ac19570b43adc1d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 193
---

# MDN — 431 Request Header Fields Too Large

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using HTTP cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md) · [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md) · [Cookie header](Web-HTTP-Reference-Headers-Cookie--9a086dc7d9.md) · [Referer header](Web-HTTP-Reference-Headers-Referer--03accde115.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [414 URI Too Long](Web-HTTP-Reference-Status-414--6414bcf45d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/431) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/431/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/431/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc6585/#section-5`

## Reference text

The HTTP **`431 Request Header Fields Too Large`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the server refuses to process the request because the request's [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md) are too long.
The request may be resubmitted after reducing the size of the request headers.

431 can be used when the total size of request headers is too large or when a single header field is too large.
To help clients running into this error, indicate which of the two is the problem in the response body and, ideally, say which headers are too large.
This lets people attempt to fix the problem, such as by clearing cookies.

Servers will often produce this status if:

- The [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) URL is too long
- There are too many [Cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md) sent in the request

## Status

```http
431 Request Header Fields Too Large
```

## Examples

### Header field too large

In the following example, the [Cookie](Web-HTTP-Reference-Headers-Cookie--9a086dc7d9.md) header is too large in the request:

```http
GET /doc HTTP/1.1
Host: example.com
Cookie: cookie1=value1; cookie2=value2; cookie3=[…]
```

The server responds with a message indicating which header was problematic:

```http
HTTP/1.1 431 Request Header Fields Too Large
Content-Type: text/html

<!doctype html>
  <head>
    <title>Request Header Fields Too Large</title>
  </head>
  <body>
    <h1>Request Header Fields Too Large</h1>
    <p>The "Cookie" header was too large.</p>
  </body>
</html>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/431)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [414 URI Too Long](Web-HTTP-Reference-Status-414--6414bcf45d.md)
- [Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)
