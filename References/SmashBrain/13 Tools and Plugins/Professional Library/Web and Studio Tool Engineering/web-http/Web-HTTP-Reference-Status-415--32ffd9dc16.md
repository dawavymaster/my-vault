---
title: MDN — 415 Unsupported Media Type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/415
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 62b5399cd2808f9517ec150131c50d249de865212d60c57e040e799c2803c6ba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — 415 Unsupported Media Type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accept-Post header](Web-HTTP-Reference-Headers-Accept-Post--366436b826.md) · [Content-Encoding header](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) · [Content-Type header](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/415) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/415/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/415/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://httpwg.org/specs/rfc9110.html#status.415`

## Reference text

The HTTP **`415 Unsupported Media Type`** [client error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the server refused to accept the request because the message [content](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%20Content) format is not supported.

The format problem might be due to the request's indicated [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) or [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md), or as a result of processing the request message content.
Some servers may be strict about the expected `Content-Type` of requests.
For example, sending `UTF8` instead of `UTF-8` to specify the [UTF-8](https://developer.mozilla.org/en-US/docs/Glossary/UTF-8) charset may cause the server to consider the media type invalid.

## Status

```http
415 Unsupported Media Type
```

## Examples

### Missing content type

In the following example, the [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header is missing entirely:

```http
POST /comments HTTP/1.1
Host: example.com
Content-Length: 23

{
  "user": "belgin",
  "comment": "LGTM!"
}
```

If the server implementation expects at least a MIME type `Content-Type: application/json;` for the request at that endpoint, it may send the following response:

```http
HTTP/1.1 415 Unsupported Media Type
Date: Fri, 28 Jun 2024 12:00:00 GMT
Server: Apache/2.4.41 (Ubuntu)
Accept-Post: application/json; charset=UTF-8
Content-Length: 0
```

### Invalid content type

In the following example, the [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header is incorrectly set to URL-encoded form data when the [content](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%20Content) is in the request body instead:

```http
POST /comments HTTP/1.1
Host: example.com
Content-Length: 23
Content-Type: application/x-www-form-urlencoded

{
  "user": "belgin",
  "comment": "LGTM!"
}
```

In this case, the server responds with a 415, with the required content type for the request in the [Accept-Post](Web-HTTP-Reference-Headers-Accept-Post--366436b826.md) header:

```http
HTTP/1.1 415 Unsupported Media Type
Date: Fri, 28 Jun 2024 12:00:00 GMT
Server: Apache/2.4.41 (Ubuntu)
Accept-Post: application/json; charset=UTF-8
Content-Length: 0
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/415)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)
- [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)
- [Accept-Post](Web-HTTP-Reference-Headers-Accept-Post--366436b826.md)
