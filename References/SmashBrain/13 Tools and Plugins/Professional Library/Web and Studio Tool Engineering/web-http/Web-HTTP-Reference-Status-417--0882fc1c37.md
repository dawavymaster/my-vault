---
title: MDN — 417 Expectation Failed
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/417
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eb29d0f0124fcbcc62e5d6fb6fda393b361312d1915efcd5069a115ce35b858e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 167
---

# MDN — 417 Expectation Failed

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Expect header](Web-HTTP-Reference-Headers-Expect--41ed4763ba.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [100 Continue](Web-HTTP-Reference-Status-100--e6fa5924f1.md) · [401 Unauthorized](Web-HTTP-Reference-Status-401--1d4721811e.md) · [403 Forbidden](Web-HTTP-Reference-Status-403--dd923126a6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/417) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/417/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/417/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://httpwg.org/specs/rfc9110.html#status.417`

## Reference text

The HTTP **`417 Expectation Failed`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the expectation given in the request's [Expect](Web-HTTP-Reference-Headers-Expect--41ed4763ba.md) header could not be met.
After receiving a 417 response, a client should repeat the request without an `Expect` request header, including the file in the request body without waiting for a [100](Web-HTTP-Reference-Status-100--e6fa5924f1.md) response.
See the [Expect](Web-HTTP-Reference-Headers-Expect--41ed4763ba.md) header documentation for more details.

## Status

```http
417 Expectation Failed
```

## Examples

### Expectations unsupported

The following PUT request sends information about an intended file upload to a server.
The client uses an `Expect: 100-continue` header and no request body to avoid sending data over the network that may result in an error such as [405](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/405), [401](Web-HTTP-Reference-Status-401--1d4721811e.md), or [403](Web-HTTP-Reference-Status-403--dd923126a6.md) response:

```http
PUT /videos HTTP/1.1
Host: uploads.example.com
Content-Type: video/h264
Content-Length: 1234567890987
Expect: 100-continue
```

In this example server implementation, expectations are not supported and the presence of an `Expect` header with any value results in 417 responses:

```http
HTTP/1.1 417 Expectation Failed
Date: Fri, 28 Jun 2024 11:40:58 GMT
```

The client responds by making a request without expectations and with the [content](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%20Content) in the request body:

```http
PUT /videos HTTP/1.1
Host: uploads.example.com
Content-Type: video/h264
Content-Length: 1234567890987

[…]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/417)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [100 Continue](Web-HTTP-Reference-Status-100--e6fa5924f1.md)
- [Expect](Web-HTTP-Reference-Headers-Expect--41ed4763ba.md)
