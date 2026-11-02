---
title: MDN — 307 Temporary Redirect
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/307
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aa7049de6ad1ed4685ed4e8088508fdd0d33fc780569213f16082c760eb46502
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
---

# MDN — 307 Temporary Redirect

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SEO](../glossary/Glossary-SEO--6229f46bcc.md) · [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md) · [Location header](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [PUT request method](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/307) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/307/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/307/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.307`

## Reference text

The HTTP **`307 Temporary Redirect`** [redirection response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the resource requested has been temporarily moved to the URL in the [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header.

A browser receiving this status will automatically request the resource at the URL in the `Location` header, redirecting the user to the new page.
Search engines receiving this response will not attribute links to the original URL to the new resource, meaning no [SEO](../glossary/Glossary-SEO--6229f46bcc.md) value is transferred to the new URL.

The method and the body of the original request are reused to perform the redirected request.
In the cases where you want the request method to be changed to [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md), use [303 See Other](Web-HTTP-Reference-Status-303--50871266bf.md) instead.
This is useful when you want to give an answer to a successful [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) request that is not the uploaded resource, but a status monitor or confirmation message like "You have successfully uploaded XYZ".

The difference between `307` and [302](Web-HTTP-Reference-Status-302--561a33214d.md) is that `307` guarantees that the client **will not change** the request method and body when the redirected request is made.
With `302`, older clients incorrectly changed the method to [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md).
`307` and `302` responses are identical when the request method is [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md).

## Status

```http
307 Temporary Redirect
```

## Examples

### 307 response to a moved resource

The following [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request to is made to a resource that has a `307` redirection in place.
The [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header provides the URL of the redirected resource.

```http
GET /en-US/docs/AJAX HTTP/2
Host: developer.mozilla.org
User-Agent: curl/8.6.0
Accept: */*
```

```http
HTTP/2 307
location: /en-US/docs/Learn_web_development/Core/Scripting/Network_requests
content-type: text/plain; charset=utf-8
date: Fri, 19 Jul 2024 12:57:17 GMT
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/307)

## See also

- [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [302 Found](Web-HTTP-Reference-Status-302--561a33214d.md), the equivalent to `307`, but may modify non-[GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) methods
- [303 See Other](Web-HTTP-Reference-Status-303--50871266bf.md), temporary redirect that modifies the request method to [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md)
- [301 Moved Permanently](Web-HTTP-Reference-Status-301--b2f5527e40.md), a permanent redirect
