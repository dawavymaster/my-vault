---
title: MDN — Cacheable
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Cacheable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7a2111844058139081e3319c55dc7fa46452019028488a25dcccfdcdbc3c47d4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 267
---

# MDN — Cacheable

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache-Control header](../web-http/Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) · [Content-Location header](../web-http/Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md) · [DELETE request method](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HEAD request method](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) · [PATCH request method](../web-http/Web-HTTP-Reference-Methods-PATCH--09b6a8201b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Cacheable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/cacheable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/cacheable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **cacheable** response is an HTTP response that can be cached, that is stored to be retrieved and used later, saving a new request to the server. Not all HTTP responses can be cached; these are the constraints for an HTTP response to be cacheable:

- The method used in the request is _cacheable_, that is either a [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) or a [HEAD](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) method. A response to a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) or [PATCH](../web-http/Web-HTTP-Reference-Methods-PATCH--09b6a8201b.md) request can also be cached if freshness is indicated and the [Content-Location](../web-http/Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md) header is set, but this is rarely implemented. For example, Firefox does not support it ([Firefox bug 109553](https://bugzil.la/109553)). Other methods, like [PUT](../web-http/Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) or [DELETE](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) are not cacheable and their result cannot be cached.
- The status code of the response is _known_ by the application caching, and is _cacheable_. The following status codes are cacheable: [200](../web-http/Web-HTTP-Reference-Status-200--6a89325454.md), [203](../web-http/Web-HTTP-Reference-Status-203--469ea11471.md), [204](../web-http/Web-HTTP-Reference-Status-204--6772c75135.md), [206](../web-http/Web-HTTP-Reference-Status-206--32d1cc2235.md), [300](../web-http/Web-HTTP-Reference-Status-300--fe30794142.md), [301](../web-http/Web-HTTP-Reference-Status-301--b2f5527e40.md), [404](../web-http/Web-HTTP-Reference-Status-404--dad6c1ad7e.md), [405](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/405), [410](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/410), [414](../web-http/Web-HTTP-Reference-Status-414--6414bcf45d.md), and [501](../web-http/Web-HTTP-Reference-Status-501--0c3408385b.md).
- There are no specific headers in the response, like [Cache-Control](../web-http/Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md), with values that would prohibit caching.

Note that some requests with non-cacheable responses to a specific URI may invalidate previously cached responses from the same URI. For example, a [PUT](../web-http/Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) to `/pageX.html` will invalidate all cached responses to [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) or [HEAD](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) requests to `/pageX.html`.

When both the method of the request and the status of the response are cacheable, the response to the request can be cached:

```http
GET /pageX.html HTTP/1.1
(…)

200 OK
(…)
```

The response to a [PUT](../web-http/Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) request cannot be cached. Moreover, it invalidates cached data for requests to the same URI using [HEAD](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) or [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) methods:

```http
PUT /pageX.html HTTP/1.1
(…)

200 OK
(…)
```

The presence of the [Cache-Control](../web-http/Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) header with a particular value in the response can prevent caching:

```http
GET /pageX.html HTTP/1.1
(…)

200 OK
Cache-Control: no-cache
(…)
```

## See also

- Details about [methods and caching](https://httpwg.org/specs/rfc9110.html#rfc.section.9.2.3) are provided in the HTTP specification.
- Description of common cacheable methods: [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md), [HEAD](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md)
- Description of common non-cacheable methods: [PUT](../web-http/Web-HTTP-Reference-Methods-PUT--e2f7affe00.md), [DELETE](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md), often [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md)
