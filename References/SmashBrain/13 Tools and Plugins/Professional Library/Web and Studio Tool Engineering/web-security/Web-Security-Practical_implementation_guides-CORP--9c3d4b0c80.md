---
title: MDN — Cross-Origin Resource Policy (CORP) implementation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/CORP
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b86da33c3c0a308ba5b58eaae8df0cc15476971eb47da95cd184f651067f9cc0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 626
---

# MDN — Cross-Origin Resource Policy (CORP) implementation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Site](../glossary/Glossary-Site--1851054942.md) · [Performance: now() method](../web-api/Web-API-Performance-now--d52a9670c0.md) · [RequestInit](../web-api/Web-API-RequestInit--7425107633.md) · [Window: crossOriginIsolated property](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/CORP) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/corp/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/corp/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Cross-Origin Resource Policy (CORP) is set by the [Cross-Origin-Resource-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md) response header, which lets websites and applications opt in to protection against vulnerabilities related to certain cross-origin requests (such as those made by the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) and [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) elements). CORP is an additional layer of protection beyond the default [same-origin policy](https://developer.mozilla.org/en-US/docs/Glossary/same-origin%20policy).

## Problem

By default, the [same-origin policy](https://developer.mozilla.org/en-US/docs/Glossary/same-origin%20policy) prevents scripts from directly reading cross-origin responses, preventing user data leaks on the resource site. However, some side-channel hardware vulnerabilities, in particular [Spectre](https://en.wikipedia.org/wiki/Spectre_(security_vulnerability)), exploit modern processors' speculative execution functionality, a performance feature, to disclose sensitive data, as long as the response bytes enter the embedder's memory. In addition, Cross-Site Script Inclusion (XSSI) attacks enable obtaining cross-origin data using traditional `<script>` elements. Thus, even channels traditionally considered secure for cross-origin embedding, which therefore don't require resource provider cooperation, may be insecure.

## Solution

Use `Cross-Origin-Resource-Policy` on the resource to block [`no-cors`](../web-api/Web-API-RequestInit--7425107633.md) cross-origin requests, which are issued by default for certain APIs and elements, in particular `<script>` and `<img>` elements. As this policy is expressed via a response header, the actual request isn't prevented. Instead, the browser prevents the result from being leaked by turning the response into a network error.

The possible values are:

- `same-origin`
  - : Limits resource access to requests coming from the same _[origin](../glossary/Glossary-Origin--63ebd9f4a6.md)_. This is recommended for URLs that reply with sensitive user information or private APIs.
- `same-site`
  - : Limits resource access to requests coming from the same _[site](../glossary/Glossary-Site--1851054942.md)_. This is recommended for responses from origins whose functionality is shared across several other same-site origins. Examples include a company CDN that serves static resources, and a single sign-on (SSO) app that handles authentication.

    > [!WARNING]
    > This is more permissive than `same-origin`. The [algorithm for checking if two origins are same site](https://html.spec.whatwg.org/multipage/origin.html#same-site) is defined in the HTML standard and involves checking the _registrable domain_.

- `cross-origin`
  - : Allows resources to be accessed by cross-origin requests. This is recommended only for responses from widely-used origins, such as public CDNs or widgets. This is the default behavior if the header is not set, but it must be explicitly set in order for a cross-origin embedder using strict [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) to embed the resource.

Set the most restrictive value possible for your site.

CORP is provided by the resource provider. If you are the embedder of such cross-origin resources, you can serve your document with a [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) header with the value `require-corp`. The browser will prevent the document from loading cross-origin resources that don't explicitly send a `Cross-Origin-Resource-Policy` header that permits the embedder. This is part of making your site [cross-origin isolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md).

## Examples

### Securing the resource provider

If a resource must not be loaded cross-origin in `no-cors` mode, the response for the resource should contain:

```http
Cross-Origin-Resource-Policy: same-origin
```

### Making the embedder cross-origin isolated

To enable [SharedArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) and high-precision [Performance.now()](../web-api/Web-API-Performance-now--d52a9670c0.md), the document must be cross-origin isolated. Include the following headers on the document:

```http
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

A page using `Cross-Origin-Embedder-Policy: require-corp` may only load cross-origin resources that explicitly opt in to being embedded. Resources can opt in by using an explicit CORP:

```http
Cross-Origin-Resource-Policy: cross-origin
```

For requests made with [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md), use `Access-Control-Allow-Origin` instead:

```http
Access-Control-Allow-Origin: https://example.com
```

## See also

- [Consider deploying Cross-Origin Resource Policy](https://resourcepolicy.fyi/)
- [XS-Leaks Wiki](https://xsleaks.dev/)
- [`Access-Control-Allow-Origin`](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md)
- [`Cross-Origin-Embedder-Policy`](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md)
- [`Cross-Origin-Opener-Policy`](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md)
- [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
