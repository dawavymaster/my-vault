---
title: MDN — Preflight request
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Preflight_request
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2e611cd236754977d8356c2560123fa2a47c9e2d07e8e2345380eddb6768c293
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 200
---

# MDN — Preflight request

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](Glossary-CORS--da176def7b.md) · [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) · [Origin header](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md) · [DELETE request method](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) · [OPTIONS request method](../web-http/Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Preflight_request) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/preflight_request/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/preflight_request/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A CORS preflight request is a [CORS](Glossary-CORS--da176def7b.md) request that checks to see if the CORS protocol is understood and a server is aware using specific methods and headers.

It is an [OPTIONS](../web-http/Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md) request, using two or three HTTP request headers: [Access-Control-Request-Method](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Method), [Origin](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md), and optionally [Access-Control-Request-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Headers).

A preflight request is automatically issued by a browser and in normal cases, front-end developers don't need to craft such requests themselves. It appears when request is qualified as ["to be preflighted"](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) and omitted for [simple requests](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md).

For example, a client might be asking a server if it would allow a [DELETE](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) request, before sending a `DELETE` request, by using a preflight request:

```http
OPTIONS /resource/foo
Access-Control-Request-Method: DELETE
Access-Control-Request-Headers: x-requested-with
Origin: https://www.example.com
```

If the server allows it, then it will respond to the preflight request with an [Access-Control-Allow-Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Methods) response header, which lists `DELETE`:

```http
HTTP/1.1 204 No Content
Connection: keep-alive
Access-Control-Allow-Origin: https://www.example.com
Access-Control-Allow-Methods: POST, GET, OPTIONS, DELETE
Access-Control-Allow-Headers: X-Requested-With
Access-Control-Max-Age: 86400
```

The preflight response can be optionally cached for the requests created in the same [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL) using [Access-Control-Max-Age](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Max-Age) header like in the above example. To cache preflight responses, the browser uses a specific cache that is separate from the general HTTP cache that the browser manages. Preflight responses are never cached in the browser's general HTTP cache.

## See also

- Related glossary terms:
  - [CORS](Glossary-CORS--da176def7b.md)
- [OPTIONS](../web-http/Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md)
