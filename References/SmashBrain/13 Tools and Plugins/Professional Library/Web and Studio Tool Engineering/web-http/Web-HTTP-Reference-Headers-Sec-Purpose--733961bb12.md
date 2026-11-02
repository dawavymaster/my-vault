---
title: MDN — Sec-Purpose header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Purpose
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 071cba3bfa1082d8a1b8259ed6953f38db02f0f79f91fb901482da0027152a4b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 417
---

# MDN — Sec-Purpose header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Prefetch](../glossary/Glossary-Prefetch--4c7ac8b4d3.md) · [`rel="prefetch"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-prefetch--15ae5a6101.md) · [`<link>` HTML external resource link element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) · [Accept header](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Sec-Fetch-Dest header](Web-HTTP-Reference-Headers-Sec-Fetch-Dest--6c2409483d.md) · [Sec-Fetch-Mode header](Web-HTTP-Reference-Headers-Sec-Fetch-Mode--c92bdce6c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Purpose) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-purpose/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-purpose/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-Purpose`

## Reference text

The HTTP **`Sec-Purpose`** [fetch metadata request header](https://developer.mozilla.org/en-US/docs/Glossary/fetch%20metadata%20request%20header) indicates the purpose for which the requested resource will be used, when that purpose is something other than immediate use by the user-agent.

The only purpose that is currently defined is `prefetch`, which indicates that the resource is being requested in anticipation that it will be needed by a page that is likely to be navigated to in the near future, such as a page linked in search results or a link that a user has hovered over.
The server can use this knowledge to: adjust the caching expiry for the request, disallow the request, or perhaps to treat it differently when counting page visits.

The header is sent when a page is loaded that has a [`<link>`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element with attribute [`rel="prefetch"`](../web-html/Web-HTML-Reference-Attributes-rel-prefetch--15ae5a6101.md).
Note that if this header is set then a [Sec-Fetch-Dest](Web-HTTP-Reference-Headers-Sec-Fetch-Dest--6c2409483d.md) header in the request must be set to `empty` (any value in the [`<link>`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute [`as`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) is ignored) and the [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) header should match the value used for normal navigation requests.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Fetch Metadata Request Header](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20Metadata%20Request%20Header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes (<code>Sec-</code> prefix)</td>
    </tr>
    <tr>
      <th scope="row">
        [CORS-safelisted request header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header)
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Sec-Purpose: prefetch
```

## Directives

The allowed tokens are:

- `prefetch`
  - : The purpose is to prefetch a resource that may be needed in a probable future navigation.

## Examples

### A prefetch request

Consider the case where a browser loads a file with a [`<link>`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element that has the attribute `rel="prefetch"` and an `href` attribute containing the address of an image file.
The resulting `fetch()` should result in an HTTP request where `Sec-Purpose: prefetch`, `Sec-Fetch-Dest: empty`, and an `Accept` value that is the same as the browser uses for page navigation.

An example of such a header (on Firefox) is given below:

```http
GET /images/some_image.png HTTP/1.1
Host: example.com
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/116.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8
Accept-Language: en-US,en;q=0.5
Accept-Encoding: gzip, deflate, br
Sec-Purpose: prefetch
Connection: keep-alive
Sec-Fetch-Dest: empty
Sec-Fetch-Mode: no-cors
Sec-Fetch-Site: same-origin
Pragma: no-cache
Cache-Control: no-cache
```

> [!NOTE]
> At time of writing Firefox incorrectly sets the `Accept` header as `Accept: */*` for prefetches.
> The example has been modified to show what the `Accept` value should be.
> This issue can be tracked in [Firefox bug 1836334](https://bugzil.la/1836334).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Purpose)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Purpose)

## See also

- [Sec-Fetch-Dest](Web-HTTP-Reference-Headers-Sec-Fetch-Dest--6c2409483d.md), [Sec-Fetch-Mode](Web-HTTP-Reference-Headers-Sec-Fetch-Mode--c92bdce6c1.md), [Sec-Fetch-Site](Web-HTTP-Reference-Headers-Sec-Fetch-Site--d9cd0935b5.md), [Sec-Fetch-User](Web-HTTP-Reference-Headers-Sec-Fetch-User--a61455f342.md) fetch metadata request headers
- [Prefetch](../glossary/Glossary-Prefetch--4c7ac8b4d3.md) (Glossary)
- [`<link>`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element with attribute [`rel="prefetch"`](../web-html/Web-HTML-Reference-Attributes-rel-prefetch--15ae5a6101.md)
