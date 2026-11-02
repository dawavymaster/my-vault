---
title: MDN — 303 See Other
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/303
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f17e6bed5fe44bff48d46c8e1ec70baf04d80bebbe6e526962bcf30f8b243670
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — 303 See Other

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md) · [Location header](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [POST request method](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [PUT request method](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/303) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/303/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/303/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.303`

## Reference text

The HTTP **`303 See Other`** [redirection response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the browser should redirect to the URL in the [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header instead of rendering the requested resource.

This response code is often sent back as a result of [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) or [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) methods so the client may retrieve a confirmation, or view a representation of a real-world object (see [HTTP range-14](https://en.wikipedia.org/wiki/HTTPRange-14)).
The method to retrieve the redirected resource is always [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md).

## Status

```http
303 See Other
```

## Examples

### 303 response on form submission

The client in this example sends a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request to submit a form to a generic subscription.

```http
POST /subscribe HTTP/1.1
Host: example.com
Content-Type: application/x-www-form-urlencoded
Content-Length: 50

name=Brian%20Smith&email=brian.smith%40example.com
```

The server may send back a response with a `303` status and a confirmation page in the [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header, so the user is redirected there after receiving the response.

```http
HTTP/1.1 303 See Other
Location: https://www.example.com/confirmation/event/123
Content-Type: text/html; charset=UTF-8
Content-Length: 0
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/303)

## See also

- [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [302 Found](Web-HTTP-Reference-Status-302--561a33214d.md), a temporary redirect
- [307 Temporary Redirect](Web-HTTP-Reference-Status-307--588e1964e8.md), a temporary redirect where the request method is not modified
