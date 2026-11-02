---
title: MDN — Cross-Origin Resource Sharing (CORS) configuration
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/CORS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 62b611a38cad0e576bce4283cf12b6c1ae34c66784ad0512445f82f0c02e1460
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 496
---

# MDN — Cross-Origin Resource Sharing (CORS) configuration

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) · [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) · [Access-Control-Allow-Credentials header](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Credentials--d058f663e6.md) · [Access-Control-Allow-Headers header](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Headers--a9125fc65f.md) · [Access-Control-Allow-Origin header](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/CORS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/cors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/cors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Cross-Origin Resource Sharing (CORS) is handled using [`Access-Control-Allow-Origin`](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) and related headers. `Access-Control-Allow-Origin` defines the non-same origins that are allowed to make requests to pages on your domain (i.e., via [`XMLHttpRequest`](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) or [`fetch()`](../web-api/Web-API-Window-fetch--920006feb5.md)).

## Problem

By default, [same-origin policy](Web-Security-Defenses-Same-origin_policy--4710be36ce.md) blocks cross-origin HTTP requests initiated by scripts. There are several use cases that require cross-origin script access; for example, Content Delivery Networks (CDNs) that provide hosting for JavaScript/CSS libraries and public API endpoints. However, cross-origin access presents a major security risk and must be carefully controlled.

## Solution

Use `Access-Control-Allow-Origin` to define the non-same origins that are allowed to make requests to pages on your domain.

If present, `Access-Control-Allow-Origin` should specify the minimum possible number of origins and resources for your site to function. For example, if your server provides both a website and an API intended for remote `XMLHttpRequest` access, only the API resources should return the `Access-Control-Allow-Origin` header.

Failure to set `Access-Control-Allow-Origin` appropriately will allow unauthorized origins to read the contents of any page on your site. This can be especially dangerous if those sites are able to send credentials, potentially exposing your site to [CSRF](Web-Security-Attacks-CSRF--1e41b0dd19.md) attacks.

If credentialed access is required from specific origins, ensure `Access-Control-Allow-Origin` is set only to those origins, rather than reflecting the [`Origin`](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md) header. If public non-credentialed access is required, set `Access-Control-Allow-Origin` to `*` and omit the `Access-Control-Allow-Credentials` header. Otherwise, omit both headers.

## Examples

Allow any site to read the contents of a JavaScript library:

```http
Access-Control-Allow-Origin: *
```

> [!NOTE]
> This setting is required for [Subresource integrity](Web-Security-Practical_implementation_guides-SRI--3bb43b28d9.md) to work.

Allow `https://random-dashboard.example.org` to read the returned results of an API:

```http
Access-Control-Allow-Origin: https://random-dashboard.example.org
```

## See also

- [`Access-Control-Allow-Origin`](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md)
- [`Access-Control-Allow-Credentials`](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Credentials--d058f663e6.md)
- [`Access-Control-Allow-Headers`](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Headers--a9125fc65f.md)
- [`Access-Control-Allow-Methods`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Methods)
- [`Access-Control-Expose-Headers`](../web-http/Web-HTTP-Reference-Headers-Access-Control-Expose-Headers--a0a75a1127.md)
- [`Access-Control-Max-Age`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Max-Age)
- [`Access-Control-Request-Headers`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Headers)
- [`Access-Control-Request-Method`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Method)
- [`Origin`](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md)
- [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [CORS for Developers](https://w3c.github.io/webappsec-cors-for-developers/) from W3C (2016)
