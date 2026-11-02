---
title: MDN — HTTP header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/HTTP_header
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b8a47b98c0251a0fc6cba5a3b81412f02b103e00ba49cbacb66d69696746d995
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 259
---

# MDN — HTTP header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) · [Location header](../web-http/Web-HTTP-Reference-Headers-Location--03f47bd32f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/HTTP_header) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/http_header/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/http_header/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

An **HTTP header** is a field of an HTTP request or response that passes additional context and metadata about the request or response. For example, a request message can use headers to indicate its preferred media formats, while a response can use headers to indicate the media format of the returned body. Headers are case-insensitive, begin at the start of a line and are immediately followed by a `':'` and a header-dependent value. The value finishes at the next CRLF or at the end of the message.

The HTTP and Fetch specifications refer to a number of header categories, including:

- [Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header): Headers containing more information about the resource to be fetched or about the client itself.
- [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header): Headers with additional information about the response, like its location or about the server itself (name, version, …).
- [Representation header](https://developer.mozilla.org/en-US/docs/Glossary/Representation%20header): Metadata about the resource in the message body (e.g., encoding, media type, etc.).
- [Fetch metadata request header](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20metadata%20request%20header): Headers that provide information about the context in which the request is made.

A basic request with one header:

```http
GET /example.html HTTP/1.1
Host: example.com
```

Redirects have mandatory headers ([Location](../web-http/Web-HTTP-Reference-Headers-Location--03f47bd32f.md)):

```http
HTTP/1.1 302 Found
Location: /NewPage.html
```

A typical set of headers:

```http
HTTP/1.1 304 Not Modified
Access-Control-Allow-Origin: *
Age: 2318192
Cache-Control: public, max-age=315360000
Connection: keep-alive
Date: Mon, 18 Jul 2016 16:06:00 GMT
Server: Apache
Vary: Accept-Encoding
Via: 1.1 3dc30c7222755f86e824b93feb8b5b8c.cloudfront.net (CloudFront)
X-Amz-Cf-Id: TOl0FEm6uI4fgLdrKJx0Vao5hpkKGZULYN2TWD2gAWLtr7vlNjTvZw==
X-Backend-Server: developer6.webapp.scl3.mozilla.com
X-Cache: Hit from cloudfront
X-Cache-Info: cached
```

> [!NOTE]
> Older versions of the specification referred to:
>
> - [General header](https://developer.mozilla.org/en-US/docs/Glossary/General%20header): Headers applying to both requests and responses but with no relation to the data eventually transmitted in the body.
> - [Entity header](https://developer.mozilla.org/en-US/docs/Glossary/Entity%20header): Headers containing more information about the body of the entity, like its content length or its MIME-type (this is a superset of what are now referred to as the Representation metadata headers)

## See also

- [List of all HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md)
- Syntax of [headers](https://datatracker.ietf.org/doc/html/rfc7230#section-3.2) in the HTTP specification
- Related glossary terms:
  - [Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)
  - [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)
  - [Representation header](https://developer.mozilla.org/en-US/docs/Glossary/Representation%20header)
  - [Fetch metadata request header](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20metadata%20request%20header)
  - [Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)
  - [Forbidden response header name](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20response%20header%20name)
  - [CORS-safelisted request header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header)
  - [CORS-safelisted response header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20response%20header)
