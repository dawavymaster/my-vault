---
title: MDN — Vary header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Vary
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 25d2de4c18b1bebfbe223031acce2e162a5ebb27b4661b64a018e240d751222a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — Vary header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) · [304 Not Modified](Web-HTTP-Reference-Status-304--20b448d92b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Vary) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/vary/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/vary/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Vary`

## Reference text

The HTTP **`Vary`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) describes the parts of the request message (aside from the method and URL) that influenced the content of the response it occurs in.
Including a `Vary` header ensures that responses are separately cached based on the headers listed in the `Vary` field.
Most often, this is used to create a cache key when [content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) is in use.

The same `Vary` header value should be used on all responses for a given URL, including [304](Web-HTTP-Reference-Status-304--20b448d92b.md) `Not Modified` responses and the "default" response.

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
Vary: *
Vary: <header-name>, …, <header-nameN>
```

## Directives

- `*` (wildcard)
  - : Factors other than request headers influenced the generation of this response. Implies that the response is uncacheable.
- `<header-name>`
  - : A request header name that could have influenced the generation of this response.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Vary)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Vary)

## See also

- [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md)
- [HTTP caching: Vary](Web-HTTP-Guides-Caching--c7a858d8c2.md)
- [Understanding The Vary Header](https://www.smashingmagazine.com/2017/11/understanding-vary-header/) on smashingmagazine.com (2017)
- [Best Practices for Using the Vary Header](https://www.fastly.com/blog/best-practices-using-vary-header) on fastly.com
