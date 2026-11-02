---
title: MDN — Referrer-Policy header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0ff817795f8fd056378dc8550e871bf4cf6a59fb30ef920958fac6c841425707
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1049
---

# MDN — Referrer-Policy header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) · [HTMLElement: style property](../web-api/Web-API-HTMLElement-style--e3fa4f3b49.md) · [Request: mode property](../web-api/Web-API-Request-mode--ccf8750b05.md) · [`rel` HTML attribute](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/referrer-policy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/referrer-policy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Referrer-Policy`

## Reference text

The HTTP **`Referrer-Policy`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) controls how much [referrer information](../web-privacy/Web-Privacy-Guides-Referer_header-_privacy_and_security_concerns--d0d2e15f50.md) (sent with the [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) header) should be included with requests.
Aside from the HTTP header, you can [set this policy in HTML](#integration_with_html).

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
Referrer-Policy: no-referrer
Referrer-Policy: no-referrer-when-downgrade
Referrer-Policy: origin
Referrer-Policy: origin-when-cross-origin
Referrer-Policy: same-origin
Referrer-Policy: strict-origin
Referrer-Policy: strict-origin-when-cross-origin
Referrer-Policy: unsafe-url
```

> [!NOTE]
> The header name [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) is a misspelling of the word "referrer". The `Referrer-Policy` header does not share this misspelling.

## Directives

- `no-referrer`
  - : The [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) header will be omitted: sent requests do not include any referrer information.
- `no-referrer-when-downgrade`
  - : Send the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md), path, and query string in [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) when the protocol security level stays the same or improves (HTTP→HTTP, HTTP→HTTPS, HTTPS→HTTPS). Don't send the [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) header for requests to less secure destinations (HTTPS→HTTP, HTTPS→file).
- `origin`
  - : Send only the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) in the [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) header.
    For example, a document at `https://example.com/page.html` will send the referrer `https://example.com/`.
- `origin-when-cross-origin`
  - : When performing a [same-origin](https://developer.mozilla.org/en-US/docs/Glossary/Same-origin_policy) request, send the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md), path, and query string. Send only the origin for cross-origin requests and requests to less secure destinations (HTTPS→HTTP).
- `same-origin`
  - : Send the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md), path, and query string for [same-origin](https://developer.mozilla.org/en-US/docs/Glossary/Same-origin_policy) requests. Don't send the [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) header for cross-origin requests.
- `strict-origin`
  - : Send only the origin when the protocol security level stays the same (HTTPS→HTTPS). Don't send the [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) header to less secure destinations (HTTPS→HTTP).
- `strict-origin-when-cross-origin` (default)
  - : Send the origin, path, and query string when performing a same-origin request. For cross-origin requests send the origin (only) when the protocol security level stays same (HTTPS→HTTPS). Don't send the [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) header to less secure destinations (HTTPS→HTTP).

    > [!NOTE]
    > This is the default policy if no policy is specified, or if the provided value is invalid (see spec revision [November 2020](https://github.com/whatwg/fetch/pull/1066)). Previously the default was `no-referrer-when-downgrade`.

- `unsafe-url`
  - : Send the origin, path, and query string when performing any request, regardless of security.

    > [!WARNING]
    > This policy will leak potentially-private information from HTTPS resource URLs to insecure origins. Carefully consider the impact of this setting.

## Effect on the `Origin` header

The referrer policy also affects whether the user agent sets the [Origin](Web-HTTP-Reference-Headers-Origin--4fe477d212.md) header with the request's origin or as `null` (as well as the [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) header).

Requests using `GET` or `HEAD`, or made in `cors`, `websocket`, or `webtransport` [mode](../web-api/Web-API-Request-mode--ccf8750b05.md), are never affected: if the user agent sends an `Origin` header for them at all, it sends the request's origin, regardless of the referrer policy.

For other requests — such as HTML form submissions or `fetch()` calls using `mode: "same-origin"` or `"no-cors"` — the user agent sets `Origin` to `null` when the referrer policy is:

- `no-referrer`.
- `no-referrer-when-downgrade`, `strict-origin`, or `strict-origin-when-cross-origin`, and the request goes from an `https` origin to a URL that isn't `https`.
- `same-origin`, and the request is cross-origin.

Any other policy value leaves the `Origin` header set to the request's origin.

> [!NOTE]
> Because `fetch()` defaults to `mode: "cors"`, a same-origin `fetch()` `POST` always sends its real `Origin`, even under `Referrer-Policy: no-referrer`. The null-`Origin` behavior above therefore mainly applies to `navigate`-mode requests, like HTML form submissions, rather than to `fetch()` calls.

## Integration with HTML

You can also set referrer policies inside HTML. For example, you can set the referrer policy for the entire document with a [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element with a [name](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) of `referrer`:

```html
<meta name="referrer" content="origin" />
```

You can specify the `referrerpolicy` attribute on [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md), [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md), [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md), or [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) elements to set referrer policies for individual requests:

```html
<a href="http://example.com" referrerpolicy="origin">…</a>
```

Alternatively, you can set a `noreferrer` [link relation](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) on an `a`, `area`, or `link` elements:

```html
<a href="http://example.com" rel="noreferrer">…</a>
```

> [!WARNING]
> As seen above, the `noreferrer` link relation is written without a dash. When you specify the referrer policy for the entire document with a [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element, it should be written _with_ a dash: `<meta name="referrer" content="no-referrer">`.

## Integration with CSS

CSS can fetch resources referenced from stylesheets. These resources follow a referrer policy as well:

- External CSS stylesheets use the default policy (`strict-origin-when-cross-origin`), unless it's overwritten by a `Referrer-Policy` HTTP header on the CSS stylesheet's response.
- For [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) elements or [`style` attributes](../web-api/Web-API-HTMLElement-style--e3fa4f3b49.md), the owner document's referrer policy is used.

## Examples

### `no-referrer`

| From document              | Navigation to | Referrer used   |
| -------------------------- | ------------- | --------------- |
| `https://example.com/page` | _anywhere_    | _(no referrer)_ |

### `no-referrer-when-downgrade`

| From document               | Navigation to                   | Referrer used              |
| --------------------------- | ------------------------------- | -------------------------- |
| `https://example.com/page`  | `https://example.com/otherpage` | `https://example.com/page` |
| `https://example.com/page`  | `https://mozilla.org`           | `https://example.com/page` |
| `https://example.com/page`  | **http**://example.com          | _(no referrer)_            |
| **http**://example.com/page | _anywhere_                      | `http://example.com/page`  |

### `origin`

| From document              | Navigation to | Referrer used          |
| -------------------------- | ------------- | ---------------------- |
| `https://example.com/page` | _anywhere_    | `https://example.com/` |

### `origin-when-cross-origin`

| From document              | Navigation to                   | Referrer used              |
| -------------------------- | ------------------------------- | -------------------------- |
| `https://example.com/page` | `https://example.com/otherpage` | `https://example.com/page` |
| `https://example.com/page` | `https://mozilla.org`           | `https://example.com/`     |
| `https://example.com/page` | **http**://example.com/page     | `https://example.com/`     |

### `same-origin`

| From document              | Navigation to                   | Referrer used              |
| -------------------------- | ------------------------------- | -------------------------- |
| `https://example.com/page` | `https://example.com/otherpage` | `https://example.com/page` |
| `https://example.com/page` | `https://mozilla.org`           | _(no referrer)_            |

### `strict-origin`

| From document               | Navigation to          | Referrer used          |
| --------------------------- | ---------------------- | ---------------------- |
| `https://example.com/page`  | `https://mozilla.org`  | `https://example.com/` |
| `https://example.com/page`  | **http**://example.com | _(no referrer)_        |
| **http**://example.com/page | _anywhere_             | `http://example.com/`  |

### `strict-origin-when-cross-origin`

| From document              | Navigation to                   | Referrer used              |
| -------------------------- | ------------------------------- | -------------------------- |
| `https://example.com/page` | `https://example.com/otherpage` | `https://example.com/page` |
| `https://example.com/page` | `https://mozilla.org`           | `https://example.com/`     |
| `https://example.com/page` | **http**://example.com          | _(no referrer)_            |

### `unsafe-url`

| From document                    | Navigation to | Referrer used                    |
| -------------------------------- | ------------- | -------------------------------- |
| `https://example.com/page?q=123` | _anywhere_    | `https://example.com/page?q=123` |

### Specify a fallback policy

If you want to specify a fallback policy in case the desired policy hasn't got wide enough browser support, use a comma-separated list with the desired policy specified last:

```http
Referrer-Policy: no-referrer, strict-origin-when-cross-origin
```

In the above scenario, `no-referrer` is used only if the browser does not support the `strict-origin-when-cross-origin` policy.

> [!NOTE]
> Specifying multiple values is only supported in the `Referrer-Policy` HTTP header, and not in the `referrerpolicy` attribute.

## Browser-specific preferences/settings

### Firefox preferences

You can configure the _default_ referrer policy in Firefox preferences. The preference names are version specific:

- Firefox version 59 and later: `network.http.referer.defaultPolicy` (and `network.http.referer.defaultPolicy.pbmode` for private networks)
- Firefox versions 53 to 58: `network.http.referer.userControlPolicy`

All of these settings take the same set of values: `0 = no-referrer`, `1 = same-origin`, `2 = strict-origin-when-cross-origin`, `3 = no-referrer-when-downgrade`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy)

## See also

- [Web security > Referer header: privacy and security concerns](../web-privacy/Web-Privacy-Guides-Referer_header-_privacy_and_security_concerns--d0d2e15f50.md)
- When using [Fetch](../web-api/Web-API-Fetch_API--d5bc7c93f8.md): [Request.referrerPolicy](https://developer.mozilla.org/en-US/docs/Web/API/Request/referrerPolicy)
- [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)
- [HTTP referer on Wikipedia](https://en.wikipedia.org/wiki/HTTP_referer)
- [Tighter Control Over Your Referrers – Mozilla Security Blog](https://blog.mozilla.org/security/2015/01/21/meta-referrer/)
