---
title: MDN — Location header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Location
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d25f67da22d90c934d9defb7f92649a773309e4c51237931eef26e3bb7f41919
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — Location header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) · [Content-Location header](Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [201 Created](Web-HTTP-Reference-Status-201--15f471f688.md) · [301 Moved Permanently](Web-HTTP-Reference-Status-301--b2f5527e40.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Location) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/location/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/location/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Location`

## Reference text

The HTTP **`Location`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) indicates the URL to redirect a page to.
It only provides a meaning when served with a `3XX` [redirection response](Web-HTTP-Reference-Status--c471266999.md) or a [201 Created](Web-HTTP-Reference-Status-201--15f471f688.md) status response.

In redirections, the HTTP method used to make the redirected request to fetch the page pointed to by `Location` depends on the original method and the kind of redirection:

- [303 See Other](Web-HTTP-Reference-Status-303--50871266bf.md) responses always result in a [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request in the redirection.
- [307 Temporary Redirect](Web-HTTP-Reference-Status-307--588e1964e8.md) and [308 Permanent Redirect](Web-HTTP-Reference-Status-308--7765e19823.md) use the same method as the initiating request.
- [301 Moved Permanently](Web-HTTP-Reference-Status-301--b2f5527e40.md) and [302 Found](Web-HTTP-Reference-Status-302--561a33214d.md) should use the same request method as the initiating request, although this is not guaranteed for older user-agents.

All responses with one of the above status codes include a `Location` header.

In cases of resource creation, it indicates the URL of the newly-created resource so that a client can make a request for it immediately.

`Location` and [Content-Location](Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md) are different.
`Content-Location` indicates the URL to use to directly access the resource in future when [content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) occurred.
`Location` is associated with the response, while [Content-Location](Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md) is associated with the representation that was returned.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Location: <url>
```

## Directives

- `<url>`
  - : May be relative to the request URL or an absolute URL.

## Examples

```http
Location: /index.html
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Location)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Location)

## See also

- [Content-Location](Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md)
- Status responses including a `Location` header: [201](Web-HTTP-Reference-Status-201--15f471f688.md), [301](Web-HTTP-Reference-Status-301--b2f5527e40.md), [302](Web-HTTP-Reference-Status-302--561a33214d.md), [303](Web-HTTP-Reference-Status-303--50871266bf.md), [307](Web-HTTP-Reference-Status-307--588e1964e8.md), [308](Web-HTTP-Reference-Status-308--7765e19823.md).
