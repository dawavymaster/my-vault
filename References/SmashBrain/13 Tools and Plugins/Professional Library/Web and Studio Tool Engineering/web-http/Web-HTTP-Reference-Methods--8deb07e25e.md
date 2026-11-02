---
title: MDN — HTTP request methods
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 01953e7460727d5b110b77d68a6f3fc65f8b911c6f573c99d5370ee1cae4ea4f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 339
---

# MDN — HTTP request methods

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cacheable](../glossary/Glossary-Cacheable--a85b2f5ca1.md) · [Idempotent](../glossary/Glossary-Idempotent--1653046f47.md) · [Safe (HTTP Methods)](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md) · [Content-Location header](Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/methods/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/methods/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- browser-compat: `http.methods`

## Reference text

HTTP defines a set of **request methods** to indicate the purpose of the request and what is expected if the request is successful.
Although they can also be nouns, these request methods are sometimes referred to as _HTTP verbs_.
Each request method has its own semantics, but some characteristics are shared across multiple methods, specifically request methods can be [safe](../glossary/Glossary-Safe-HTTP--2a462c8c22.md), [idempotent](../glossary/Glossary-Idempotent--1653046f47.md), or [cacheable](../glossary/Glossary-Cacheable--a85b2f5ca1.md).

- [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md)
  - : The `GET` method requests a representation of the specified resource.
    Requests using `GET` should only retrieve data and should not contain a request [content](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%20Content).
- [QUERY](Web-HTTP-Reference-Methods-QUERY--c877aa62cf.md)
  - : The `QUERY` method initiates a server-side query. It requests that the target resource process the request content in a safe and idempotent manner, returning the result in the response.
    It is similar to `GET`, but allows request content with defined semantics.
- [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md)
  - : The `HEAD` method asks for a response identical to a `GET` request, but without a response body.
- [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md)
  - : The `POST` method submits an entity to the specified resource, often causing a change in state or side effects on the server.
- [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md)
  - : The `PUT` method replaces all current representations of the target resource with the request [content](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%20Content).
- [DELETE](Web-HTTP-Reference-Methods-DELETE--0dd4053345.md)
  - : The `DELETE` method deletes the specified resource.
- [CONNECT](Web-HTTP-Reference-Methods-CONNECT--980780a3a1.md)
  - : The `CONNECT` method establishes a tunnel to the server identified by the target resource.
- [OPTIONS](Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md)
  - : The `OPTIONS` method describes the communication options for the target resource.
- [TRACE](Web-HTTP-Reference-Methods-TRACE--b02d1d34f0.md)
  - : The `TRACE` method performs a message loop-back test along the path to the target resource.
- [PATCH](Web-HTTP-Reference-Methods-PATCH--09b6a8201b.md)
  - : The `PATCH` method applies partial modifications to a resource.

## Safe, idempotent, and cacheable request methods

The following table lists HTTP request methods and their categorization in terms of safety, cacheability, and idempotency.

| Method                    | Safe | Idempotent | Cacheable     |
| ------------------------- | ---- | ---------- | ------------- |
| [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md)     | Yes  | Yes        | Yes           |
| [QUERY](Web-HTTP-Reference-Methods-QUERY--c877aa62cf.md)   | Yes  | Yes        | Yes           |
| [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md)    | Yes  | Yes        | Yes           |
| [OPTIONS](Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md) | Yes  | Yes        | No            |
| [TRACE](Web-HTTP-Reference-Methods-TRACE--b02d1d34f0.md)   | Yes  | Yes        | No            |
| [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md)     | No   | Yes        | No            |
| [DELETE](Web-HTTP-Reference-Methods-DELETE--0dd4053345.md)  | No   | Yes        | No            |
| [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md)    | No   | No         | Conditional\* |
| [PATCH](Web-HTTP-Reference-Methods-PATCH--09b6a8201b.md)   | No   | No         | Conditional\* |
| [CONNECT](Web-HTTP-Reference-Methods-CONNECT--980780a3a1.md) | No   | No         | No            |

\* `POST` and `PATCH` are cacheable when responses explicitly include [freshness](Web-HTTP-Guides-Caching--c7a858d8c2.md) information and a matching [Content-Location](Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md) header.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md)
