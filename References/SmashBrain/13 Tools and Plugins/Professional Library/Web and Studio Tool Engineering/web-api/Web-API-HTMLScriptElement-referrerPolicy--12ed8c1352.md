---
title: 'MDN — HTMLScriptElement: referrerPolicy property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/referrerPolicy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b4c8269dd06957454cbb3080f7f94320630fcb2b1fb3c39cd4bf1527af231523
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 378
---

# MDN — HTMLScriptElement: referrerPolicy property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLIFrameElement: referrerPolicy property](Web-API-HTMLIFrameElement-referrerPolicy--d03e32903e.md) · [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [Referer header](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) · [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/referrerPolicy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlscriptelement/referrerpolicy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlscriptelement/referrerpolicy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLScriptElement.referrerPolicy`

## Reference text

The **`referrerPolicy`** property of the
[HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md) interface reflects the HTML
[`referrerpolicy`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) of the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element, which defines how the referrer is set when fetching the script and any scripts it imports.

## Value

A string; one of the following:

- `no-referrer`
  - : The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will be omitted entirely. No referrer
    information is sent along with requests.
- `no-referrer-when-downgrade`
  - : The URL is sent
    as a referrer when the protocol security level stays the same (e.g.HTTP→HTTP,
    HTTPS→HTTPS), but isn't sent to a less secure destination (e.g., HTTPS→HTTP).
- `origin`
  - : Only send the origin of the document as the referrer in all cases.
    The document `https://example.com/page.html` will send the referrer
    `https://example.com/`.
- `origin-when-cross-origin`
  - : Send a full URL when performing a same-origin request, but only send the origin of
    the document for other cases.
- `same-origin`
  - : A referrer will be sent for [same-site origins](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md), but
    cross-origin requests will contain no referrer information.
- `strict-origin`
  - : Only send the origin of the document as the referrer when the protocol security
    level stays the same (e.g., HTTPS→HTTPS), but don't send it to a less secure
    destination (e.g., HTTPS→HTTP).
- `strict-origin-when-cross-origin` (default)
  - : This is the user agent's default behavior if no policy is specified. Send a full URL when performing a same-origin request, only send the origin when the
    protocol security level stays the same (e.g., HTTPS→HTTPS), and send no header to a
    less secure destination (e.g., HTTPS→HTTP).
- `unsafe-url`
  - : Send a full URL when performing a same-origin or cross-origin request. This policy
    will leak origins and paths from TLS-protected resources to insecure origins.
    Carefully consider the impact of this setting.

> [!NOTE]
> An empty string value (`""`) is both the default
> value, and a fallback value if `referrerpolicy` is not supported. If
> `referrerpolicy` is not explicitly specified on the
> `<script>` element, it will adopt a higher-level referrer policy,
> i.e., one set on the whole document or domain. If a higher-level policy is not
> available, the empty string is treated as being equivalent to
> `no-referrer-when-downgrade`.

## Examples

```js
const scriptElem = document.createElement("script");
scriptElem.src = "/";
scriptElem.referrerPolicy = "unsafe-url";
document.body.appendChild(scriptElem);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/referrerPolicy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/referrerPolicy)

## See also

- [HTMLIFrameElement.referrerPolicy](Web-API-HTMLIFrameElement-referrerPolicy--d03e32903e.md)
