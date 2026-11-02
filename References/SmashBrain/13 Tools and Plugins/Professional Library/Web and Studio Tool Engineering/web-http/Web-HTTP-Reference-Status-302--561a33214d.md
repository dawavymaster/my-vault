---
title: MDN — 302 Found
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/302
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e68032ec1107a58d5799660a64dd5977ec1c35464e35b4d9085f00649e70da9c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 227
---

# MDN — 302 Found

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SEO](../glossary/Glossary-SEO--6229f46bcc.md) · [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md) · [Location header](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [POST request method](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [PUT request method](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/302) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/302/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/302/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.302`

## Reference text

The HTTP **`302 Found`** [redirection response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the requested resource has been temporarily moved to the URL in the [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header.

A browser receiving this status will automatically request the resource at the URL in the `Location` header, redirecting the user to the new page.
Search engines receiving this response will not attribute links to the original URL to the new resource, meaning no [SEO](../glossary/Glossary-SEO--6229f46bcc.md) value is transferred to the new URL.

> [!NOTE]
> In the [Fetch Standard](https://fetch.spec.whatwg.org/#http-redirect-fetch), when a user agent receives a `302` in response to a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request, it uses the [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) method in the subsequent redirection request, as permitted by the HTTP [specification](#specifications).
> To avoid user agents modifying the request, use [307 Temporary Redirect](Web-HTTP-Reference-Status-307--588e1964e8.md) instead, as altering the method after a `307` response is prohibited.
>
> In cases where you want any request method to be changed to [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md), use [303 See Other](Web-HTTP-Reference-Status-303--50871266bf.md).
> This is useful when you want to give a response to a [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) method that is not the uploaded resource but a confirmation message such as: "you successfully uploaded XYZ".

## Status

```http
302 Found
```

## Examples

### 302 response with new URL

```http
GET /profile HTTP/1.1
Host: www.example.com
```

```http
HTTP/1.1 302 Found
Location: https://www.example.com/new-profile-url
Content-Type: text/html; charset=UTF-8
Content-Length: 0
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/302)

## See also

- [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [307 Temporary Redirect](Web-HTTP-Reference-Status-307--588e1964e8.md), equivalent to `302` but the request method is not modified
- [303 See Other](Web-HTTP-Reference-Status-303--50871266bf.md), a temporary redirect that changes the method to [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md)
- [301 Moved Permanently](Web-HTTP-Reference-Status-301--b2f5527e40.md), a permanent redirect.
