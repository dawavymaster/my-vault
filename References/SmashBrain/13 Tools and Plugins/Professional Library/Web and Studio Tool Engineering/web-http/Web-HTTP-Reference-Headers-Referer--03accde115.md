---
title: MDN — Referer header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: df4ef44f07e7d45599199183ccacb9ca9553b871e3878e993962447397c8958a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 368
---

# MDN — Referer header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) · [`<meta http-equiv>` HTML attribute](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md) · [Referrer-Policy header](Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) · [Refresh header](Web-HTTP-Reference-Headers-Refresh--855dbf7483.md) · [Referer header: Privacy and security concerns](../web-privacy/Web-Privacy-Guides-Referer_header-_privacy_and_security_concerns--d0d2e15f50.md) · [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/referer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/referer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Referer`

## Reference text

The HTTP **`Referer`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) contains the absolute or partial address from which a resource has been requested.
The `Referer` header allows a server to identify referring pages that people are visiting from or where requested resources are being used.
This data can be used for analytics, logging, optimized caching, and more.

When you click a link, the `Referer` contains the address of the page that includes the link.
When you make resource requests to another domain, the `Referer` contains the address of the page that uses the requested resource.

The `Referer` header can contain an _origin_, _path_, and _querystring_, and may not contain [URL fragments](../web-uri/Web-URI-Reference-Fragment--4ebdbf920a.md) (i.e., `#section`) or `username:password` information.
The request's _referrer policy_ defines the data that can be included. See [Referrer-Policy](Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) for more [information](Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) and [examples](Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md).

The `Referer` should also be sent in requests following a [Refresh](Web-HTTP-Reference-Headers-Refresh--855dbf7483.md) response (or equivalent [`<meta http-equiv="refresh" content="...">`](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md)) that causes a navigation to a new page, if permitted by the referrer policy.

> [!NOTE]
> The header name "referer" is actually a misspelling of the word "referrer".
> See [HTTP referer on Wikipedia](https://en.wikipedia.org/wiki/HTTP_referer) for more details.

> [!WARNING]
> This header may have undesirable consequences for user security and privacy.
> See [Referer header: privacy and security concerns](../web-privacy/Web-Privacy-Guides-Referer_header-_privacy_and_security_concerns--d0d2e15f50.md) for more information and mitigation hints.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Referer: <url>
```

## Directives

- `<url>`
  - : An absolute or partial address of the web page that makes the request.
    URL fragments (i.e., `#section`) and user info (i.e., `username:password` in `https://username:password@example.com/foo/bar/`) are not included.
    Origin, path, and query string may be included, depending on the [referrer policy](Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md).

## Examples

```http
Referer: https://developer.mozilla.org/en-US/docs/Web/JavaScript
Referer: https://example.com/page?q=123
Referer: https://example.com/
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referer)

## See also

- [Referrer-Policy](Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md)
- [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)
- [Fetch](../web-api/Web-API-Fetch_API--d5bc7c93f8.md): [Request.referrerPolicy](https://developer.mozilla.org/en-US/docs/Web/API/Request/referrerPolicy)
- [Tighter Control Over Your Referrers – Mozilla Security Blog](https://blog.mozilla.org/security/2015/01/21/meta-referrer/)
- [HTTP referer on Wikipedia](https://en.wikipedia.org/wiki/HTTP_referer)
