---
title: MDN — Referrer policy configuration
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/Referrer_policy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b720bb58bef6940b5606dd0559288c22ff08180b4345d058e89cd41a0ababa6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 516
---

# MDN — Referrer policy configuration

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [`<head>` HTML document metadata (header) element](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta http-equiv>` HTML attribute](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md) · [Referer header](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/Referrer_policy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/referrer_policy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/referrer_policy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [`Referrer-Policy`](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) header provides fine-grained control over how and when browsers transmit the [`Referer`](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header.

## Problem

When a user navigates to a site via a hyperlink, or when a website loads an external resource, browsers inform the destination site of the origin of the requests via the HTTP `Referer` (sic) header. Although this can be useful for a variety of purposes, it can also pose a risk to the [privacy](../web-privacy/Web-Privacy--0ba38ab3ea.md) of users.

For example, if a page at `https://example.com/page.html` contains the following HTML:

```html
<img src="https://not.example.com/image.jpg" />
```

The browser will send a request like this:

```http
GET /image.jpg HTTP/1.1
Host: not.example.com
Referer: https://example.com/page.html
```

`not.example.com` now knows where the request came from. Even this small amount of information poses a privacy risk.

Other cases could result in the browser transmitting internal-use-only URLs, which it may not have intended to reveal, or URL parameters containing sensitive information.

## Solution

Use [`Referrer-Policy`](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) to limit the information available in the `Referer` header or to stop the `Referer` header from being sent altogether.

The most useful directives available for `Referrer-Policy` are listed below, in decreasing order of strictness. Choose the strictest one that still allows your site to function properly:

- `no-referrer`: Never send the `Referer` header.
- `same-origin`: Send the `Referrer` header, but only on same-origin requests.
- `strict-origin`: Send the `Referrer` header to all origins, but only include the URL without the path (e.g., `https://example.com/`).
- `strict-origin-when-cross-origin`: Send the full `Referrer` header on same-origin requests and only the URL without the path on cross-origin requests. This is the default value.

While there are other `Referrer-Policy` directives, they do not protect user privacy or limit exposure as effectively as the options listed above. In recent versions of Firefox and Safari, "unsafe" directives (`no-referrer-when-downgrade`, `origin-when-cross-origin`, and `unsafe-url`) behave like `strict-origin-when-cross-origin`.

If you are unable to use the `Referrer-Policy` header, you can alternatively set page-wide policies using a [`<meta http-equiv="Referrer-Policy" content="…">`](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md) element. This should be the first [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element that appears in the document [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md). You can also set policies on individual elements using the [`referrerpolicy`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) HTML attribute and on individual [fetch](../web-api/Web-API-Window-fetch--920006feb5.md) requests using the [Request.referrerPolicy](https://developer.mozilla.org/en-US/docs/Web/API/Request/referrerPolicy) property.

## Examples

On `example.com`, send the `Referer` header only when loading or linking to other `example.com` resources:

```http
Referrer-Policy: same-origin
```

Send the shortened referrer on cross-origin requests and the full referrer on same-origin requests:

```http
Referrer-Policy: strict-origin-when-cross-origin
```

Disable referrers for browsers that don't support `strict-origin-when-cross-origin`; use `strict-origin-when-cross-origin` for browsers that do:

```http
Referrer-Policy: no-referrer, strict-origin-when-cross-origin
```

Do the same, but with a `<meta>` element:

```html
<meta
  http-equiv="Referrer-Policy"
  content="no-referrer, strict-origin-when-cross-origin" />
```

The `referrerpolicy` attribute doesn't support multiple values, so only set `no-referrer`:

```html
<a href="https://example.org/" referrerpolicy="no-referrer"> My link </a>
```

## See also

- [Referer header: Privacy and security concerns](../web-privacy/Web-Privacy-Guides-Referer_header-_privacy_and_security_concerns--d0d2e15f50.md)
