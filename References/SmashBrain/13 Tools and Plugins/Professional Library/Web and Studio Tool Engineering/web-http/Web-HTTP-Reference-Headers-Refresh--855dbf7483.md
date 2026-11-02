---
title: MDN — Refresh header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Refresh
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5382f971a754fde753c97a9d40b59fb2dcc4ef4bb75ea974e7b216e0cdde1f00
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 314
---

# MDN — Refresh header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: referrer property](../web-api/Web-API-Document-referrer--67570b8b30.md) · [Window: load event](../web-api/Web-API-Window-load_event--2e859ee927.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta http-equiv>` HTML attribute](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md) · [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md) · [Referer header](Web-HTTP-Reference-Headers-Referer--03accde115.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Refresh) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/refresh/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/refresh/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Refresh`

## Reference text

The HTTP **`Refresh`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) directs a web browser to either refresh or redirect the page when a specified amount of time has passed after the page was fully loaded.
It is exactly equivalent to using [`<meta http-equiv="refresh" content="...">`](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md) in HTML.

> [!NOTE]
> Even though it's present in the HTTP response, the `Refresh` header is still handled by the HTML loading machinery and happens after HTTP or JavaScript redirects. See [redirection order of precedence](Web-HTTP-Guides-Redirections--b80dfea8ec.md) for more information.

> [!NOTE]
> When a refresh redirects to a new page, the [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) header is included in the request for the new page (if permitted by the [Referrer-Policy](Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md)), and [document.referrer](../web-api/Web-API-Document-referrer--67570b8b30.md) is set to the referrer URL after navigating.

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
Refresh: <time>
Refresh: <time>, url=<url>
Refresh: <time>; url=<url>
```

- `<time>`
  - : A non-negative number of seconds after which to refresh the page. Fractional parts are recognized but ignored; you should only specify integers.
- `<url>` *[optional]*
  - : If present, the browser will redirect to the specified URL instead of refreshing with the current URL. This URL can be quoted or unquoted. The `url=` prefix is case-insensitive and optional.

## Examples

### Refreshing a page after a specific time

This header will cause the browser to refresh the page 5 seconds after it is fully loaded (that is, after the [load](../web-api/Web-API-Window-load_event--2e859ee927.md) event):

```http
Refresh: 5
```

### Redirecting after a specific time

This header will cause the browser to redirect to a URL 5 seconds after the page is fully loaded:

```http
Refresh: 5; url=https://example.com/
```

> [!NOTE]
> See the [`http-equiv="refresh"`](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md) attribute in the HTML reference for important information about accessibility implications of automatic redirects.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Refresh)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Refresh)

## See also

- [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md)
- [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md)
- [The Refresh header is still with us](https://lists.w3.org/Archives/Public/ietf-http-wg/2019JanMar/0197.html) HTTP Working Group message (2019)
