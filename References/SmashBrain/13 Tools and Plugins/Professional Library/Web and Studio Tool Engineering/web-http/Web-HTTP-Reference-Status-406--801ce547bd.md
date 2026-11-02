---
title: MDN — 406 Not Acceptable
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/406
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c2ffd782831d271a084db407b695476458170a05076c50e65dbe410967caca2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 217
---

# MDN — 406 Not Acceptable

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) · [Accept header](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Accept-Encoding header](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md) · [Accept-Language header](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [200 OK](Web-HTTP-Reference-Status-200--6a89325454.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/406) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/406/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/406/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.406`

## Reference text

The HTTP **`406 Not Acceptable`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the server could not produce a response matching the list of acceptable values defined in the request's [proactive content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) headers and that the server was unwilling to supply a default representation.

Proactive content negotiation headers include:

- [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md)
- [Accept-Encoding](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md)
- [Accept-Language](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md)

A server may return responses that differ from the request's accept headers.
In such cases, a [200](Web-HTTP-Reference-Status-200--6a89325454.md) response with a default resource that doesn't match the client's list of acceptable content negotiation values may be preferable to sending a 406 response.

If a server returns a 406, the body of the message should contain the list of available representations for the resource, allowing the user to choose, although no standard way for this is defined.

## Status

```http
406 Not Acceptable
```

## Examples

### Content type not available

The following request assumes that `www.example.com/docs/doc1` supports sending a document back as `application/rtf`:

```http
GET /docs/doc1 HTTP/1.1
Host: example.com
Accept: application/rtf;
```

In this example, the server implementation does not fallback to a default content type like `text/html` or `application/json`, but returns a 406 instead:

```http
HTTP/1.1 406 Not Acceptable
Date: Wed, 26 Jun 2024 12:00:00 GMT
Server: Apache/2.4.1 (Unix)
Content-Type: application/json

{
  "code": "UnsupportedType",
  "message": "Only 'text/html' or 'application/json' content types supported.",
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/406)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md)
- [Accept-Encoding](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md)
- [Accept-Language](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md)
- HTTP [content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md)
