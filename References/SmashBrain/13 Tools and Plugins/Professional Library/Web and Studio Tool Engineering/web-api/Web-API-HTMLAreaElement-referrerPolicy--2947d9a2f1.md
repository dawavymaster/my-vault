---
title: 'MDN — HTMLAreaElement: referrerPolicy property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/referrerPolicy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8aa5be36d0302e8c42d63571976c9873d9fa7528ff0a0fec4d3330c14f86f2e7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 303
---

# MDN — HTMLAreaElement: referrerPolicy property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAnchorElement: referrerPolicy property](Web-API-HTMLAnchorElement-referrerPolicy--1f24fec318.md) · [HTMLIFrameElement: referrerPolicy property](Web-API-HTMLIFrameElement-referrerPolicy--d03e32903e.md) · [`<area>` HTML image map area element](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) · [Referer header](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) · [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/referrerPolicy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlareaelement/referrerpolicy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlareaelement/referrerpolicy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLAreaElement.referrerPolicy`

## Reference text

The
**`HTMLAreaElement.referrerPolicy`**
property reflect the HTML [`referrerpolicy`](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) attribute of the
[area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) element defining which referrer is sent when fetching the
resource.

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

## Examples

```html
<img usemap="#my-map" width="100" height="100" src="/img/logo@2x.png" />
<map id="my-map" name="my-map"></map>
```

```js
const elt = document.createElement("area");
elt.href = "/img2.png";
elt.shape = "rect";
elt.referrerPolicy = "no-referrer";
elt.coords = "0,0,100,100";
const map = document.getElementById("my-map");

map.appendChild(elt);
// When clicked, the area's link will not send a referrer header.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/referrerPolicy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/referrerPolicy)

## See also

- [HTMLImageElement.referrerPolicy](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/referrerPolicy),
  [HTMLAnchorElement.referrerPolicy](Web-API-HTMLAnchorElement-referrerPolicy--1f24fec318.md), and
  [HTMLIFrameElement.referrerPolicy](Web-API-HTMLIFrameElement-referrerPolicy--d03e32903e.md).
