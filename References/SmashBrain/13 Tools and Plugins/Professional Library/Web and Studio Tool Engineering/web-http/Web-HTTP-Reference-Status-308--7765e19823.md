---
title: MDN — 308 Permanent Redirect
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/308
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 346f3f76420b7a2f101367be2d75b284bc1d8ed7d8cc023a68d2f7429ac27d42
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — 308 Permanent Redirect

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md) · [Location header](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [301 Moved Permanently](Web-HTTP-Reference-Status-301--b2f5527e40.md) · [302 Found](Web-HTTP-Reference-Status-302--561a33214d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/308) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/308/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/308/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- browser-compat: `http.status.308`

## Reference text

The HTTP **`308 Permanent Redirect`** [redirection response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the requested resource has been permanently moved to the URL given by the [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header.

A browser receiving this status will automatically request the resource at the URL in the `Location` header, redirecting the user to the new page.

The request method and the body **will not be modified** by the client in the redirected request.
A [301 Moved Permanently](Web-HTTP-Reference-Status-301--b2f5527e40.md) requires the request method and the body to remain unchanged when redirection is performed, but this is incorrectly handled by older clients to use the [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) method instead.

> [!NOTE]
> Some Web applications may use the `308 Permanent Redirect` in a non-standard way and for different purposes.
> For example, Google Drive uses a `308 Resume Incomplete` response to indicate to the client when an unfinished upload has stalled.
> See [Perform a resumable download](https://developers.google.com/workspace/drive/api/guides/manage-uploads) on the Google Drive documentation for more information.

## Status

```http
308 Permanent Redirect
```

## Examples

### 308 response to a moved resource

```http
GET /featured HTTP/1.1
Host: www.example.org
```

```http
HTTP/1.1 308 Permanent Redirect
Location: http://www.example.com/featured
Content-Length: 0
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/308)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/308)

## See also

- [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [301 Moved Permanently](Web-HTTP-Reference-Status-301--b2f5527e40.md), the equivalent of this status code that may modify the request method when it is not a [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md)
- [302 Found](Web-HTTP-Reference-Status-302--561a33214d.md), a temporary redirect
