---
title: 'MDN — HTMLIFrameElement: referrerPolicy property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/referrerPolicy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e732ac7528ee2cfeb4995874d562e0dfe149e6e862651ed19ae2a2445ea1b201
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 286
---

# MDN — HTMLIFrameElement: referrerPolicy property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAnchorElement: referrerPolicy property](Web-API-HTMLAnchorElement-referrerPolicy--1f24fec318.md) · [HTMLAreaElement: referrerPolicy property](Web-API-HTMLAreaElement-referrerPolicy--2947d9a2f1.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Referer header](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) · [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/referrerPolicy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmliframeelement/referrerpolicy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmliframeelement/referrerpolicy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLIFrameElement.referrerPolicy`

## Reference text

The
**`HTMLIFrameElement.referrerPolicy`**
property reflects the HTML [`referrerpolicy`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute of the
[iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element defining which referrer is sent when fetching the
resource.

## Value

- `no-referrer`
  - : The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will be omitted entirely. No referrer
    information is sent along with requests.
- `no-referrer-when-downgrade`
  - : The URL is sent
    as a referrer when the protocol security level stays the same (HTTP→HTTP,
    HTTPS→HTTPS), but isn't sent to a less secure destination (HTTPS→HTTP).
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
    level stays the same (HTTPS→HTTPS), but don't send it to a less secure destination
    (HTTPS→HTTP).
- `strict-origin-when-cross-origin` (default)
  - : This is the user agent's default behavior if no policy is specified. Send a full URL when performing a same-origin request, only send the origin when the
    protocol security level stays the same (HTTPS→HTTPS), and send no header to a less
    secure destination (HTTPS→HTTP).
- `unsafe-url`
  - : Send a full URL when performing a same-origin or cross-origin request.

    > [!NOTE]
    > This policy will leak origins and paths from TLS-protected resources
    > to insecure origins. Carefully consider the impact of this setting.

## Examples

```js
const iframe = document.createElement("iframe");
iframe.src = "/";
iframe.referrerPolicy = "unsafe-url";
const body = document.querySelector("body");
body.appendChild(iframe); // Fetch the image using the complete URL as the referrer
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/referrerPolicy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/referrerPolicy)

## See also

- [HTMLAnchorElement.referrerPolicy](Web-API-HTMLAnchorElement-referrerPolicy--1f24fec318.md),
  [HTMLAreaElement.referrerPolicy](Web-API-HTMLAreaElement-referrerPolicy--2947d9a2f1.md), and
  [HTMLAreaElement.referrerPolicy](Web-API-HTMLAreaElement-referrerPolicy--2947d9a2f1.md).
