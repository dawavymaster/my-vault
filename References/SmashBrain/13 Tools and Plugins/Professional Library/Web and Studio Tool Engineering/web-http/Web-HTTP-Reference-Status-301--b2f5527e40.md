---
title: MDN — 301 Moved Permanently
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/301
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd2932fc87b757db603e44c2129b2b1d17b8086120499e79181909094e14973f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 208
---

# MDN — 301 Moved Permanently

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SEO](../glossary/Glossary-SEO--6229f46bcc.md) · [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md) · [Location header](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [POST request method](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/301) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/301/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/301/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.301`

## Reference text

The HTTP **`301 Moved Permanently`** [redirection response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the requested resource has been permanently moved to the URL in the [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header.

A browser receiving this status will automatically request the resource at the URL in the `Location` header, redirecting the user to the new page.
Search engines receiving this response will attribute links to the original URL to the redirected resource, passing the [SEO](../glossary/Glossary-SEO--6229f46bcc.md) ranking to the new URL.

> [!NOTE]
> In the [Fetch Standard](https://fetch.spec.whatwg.org/#http-redirect-fetch), when a user agent receives a `301` in response to a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request, it uses the [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) method in the subsequent redirection request, as permitted by the HTTP [specification](#specifications).
> To avoid user agents modifying the request, use [308 Permanent Redirect](Web-HTTP-Reference-Status-308--7765e19823.md) instead, as altering the method after a `308` response is prohibited.

## Status

```http
301 Moved Permanently
```

## Examples

### 301 response to a moved resource

The following [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request is made to a resource with a `301` redirection in place.

```http
GET /en-US/docs/AJAX HTTP/2
Host: developer.mozilla.org
User-Agent: curl/8.6.0
Accept: */*
```

The response includes the `301` status along with the [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header that indicates the URL where the resource has moved.

```http
HTTP/2 301
cache-control: max-age=2592000,public
location: /en-US/docs/Learn_web_development/Core/Scripting/Network_requests
content-type: text/plain; charset=utf-8
date: Fri, 19 Jul 2024 12:57:17 GMT
content-length: 97

Moved Permanently. Redirecting to /en-US/docs/Learn_web_development/Core/Scripting/Network_requests
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/301)

## See also

- [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [308 Permanent Redirect](Web-HTTP-Reference-Status-308--7765e19823.md) equivalent to `301`, but the request method is not modified
- [302 Found](Web-HTTP-Reference-Status-302--561a33214d.md) temporary redirect
