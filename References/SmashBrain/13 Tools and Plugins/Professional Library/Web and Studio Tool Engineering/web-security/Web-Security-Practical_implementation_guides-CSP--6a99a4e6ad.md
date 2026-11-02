---
title: MDN — Content Security Policy (CSP) implementation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/CSP
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 424502e2948cafb7219f6b47fa787760b37d5b34a1b038a5b4ef512076681f00
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1202
---

# MDN — Content Security Policy (CSP) implementation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget: addEventListener() method](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTML attribute reference](../web-html/Web-HTML-Reference-Attributes--abac20c47e.md) · [`<head>` HTML document metadata (header) element](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta http-equiv>` HTML attribute](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/CSP) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/csp/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/csp/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [`Content-Security-Policy`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) HTTP header provides fine-grained control over the code that can be loaded on a site, and what it is allowed to do.

## Problem

The main problem this article focuses on is cross-site scripting ([XSS](https://developer.mozilla.org/en-US/docs/Glossary/Cross-site_scripting)) attacks. These are generally due to a lack of control and awareness of the sources from which site resources are loaded. This problem gets more difficult to manage as sites become larger and more complex and increasingly rely on third-party resources such as JavaScript libraries.

> [!NOTE]
> CSP is one part of a complete strategy for protecting against XSS attacks. There are other factors involved, such as [output encoding](Web-Security-Attacks-XSS--a8a80c2560.md) and [sanitization](Web-Security-Attacks-XSS--a8a80c2560.md), which are also important.

CSP can also help to fix other problems, which are covered in other articles:

- Preventing [clickjacking](Web-Security-Attacks-Clickjacking--bee057a65d.md) by stopping your site being embedded into [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements. This is done using the CSP [`frame-ancestors`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-frame-ancestor--e158d466e1.md) directive.
- Preventing [manipulator in the middle](Web-Security-Attacks-MITM--27dd614a85.md) (MiTM) attacks by upgrading any HTTP connections to HTTPS. This is helped by the CSP [`upgrade-insecure-requests`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-upgrade-insecu--2e509b90b5.md) directive. See [Upgrading insecure requests](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md).

## Solution

Implementing a [strict CSP](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) is the best way to mitigate XSS vulnerabilities with CSP. This uses [nonce-](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) or [hash-](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md)based fetch directives to ensure that only scripts and/or styles that include the correct [nonce](https://developer.mozilla.org/en-US/docs/Glossary/Nonce) or hash will be executed. JavaScript inserted by a hacker will simply not run.

Strict CSPs also:

- Disable the use of unsafe [inline JavaScript](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md), meaning inline [event handler attributes](../web-html/Web-HTML-Reference-Attributes--abac20c47e.md) such as `onclick`. This prevents improperly-escaped user inputs from being interpreted by the web browser as JavaScript.
- Disable the use of [risky API calls such as `eval()`](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md), which is another effect of the `script-src` directive.
- Disable all object embeds via `object-src 'none'`.
- Disable uses of the `<base>` element to set a base URI via `base-uri 'none';`.

Strict CSPs are preferred over [location-based](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) policies, also called allowlist policies, where you specify which domains scripts can be run from. This is because allowlist policies often end up allowing unsafe domains, which defeats the entire point of having a CSP, and they can get very large and unwieldy, especially if you are trying to permit services that require many third-party scripts to function.

### Steps for implementing CSP

Implement a strict CSP, then start to pinpoint resources that are failing to load as a result of the policy, taking steps to work around these issues.

> [!NOTE]
> Before implementing any actual CSP with the `Content-Security-Policy` header, you are advised to first test it out using the [`Content-Security-Policy-Report-Only`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md) HTTP header; see [Report-only CSPs](#report-only_csps) below.

1. Decide whether to use nonces or hashes. You should use nonces if you can dynamically generate content or hashes if you need to serve static content.
2. Implement a strict CSP, as outlined in the [Solution](#solution) section. Make sure that external and internal scripts (included via [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements) that you want to run have the correct nonce inserted into the [`nonce`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) attributes by the server. If you are instead using hashes, external scripts should have the correct hash inserted into [`integrity`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) attributes.
3. If an allowed script goes on to load third-party scripts, those scripts will fail to load because they won't have the required nonce or hash. Mitigate this problem by adding the [`strict-dynamic`](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) directive, which gives scripts loaded by the first script the same level of trust without being explicitly given a nonce or hash.
4. Refactor patterns disallowed by the strict CSP, such as inline event handlers and `eval()`. For example, replace inline event handlers with [`addEventListener()`](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) calls inside scripts.
5. Unless sites need the ability to include embeds, their execution should be disabled with `object-src 'none'`.
6. If you are unable to remove usages of `eval()`, you can add the [`unsafe-eval`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) keyword to your strict CSP to allow them, although this makes the CSP significantly weaker.
7. If you are unable to remove event handler attributes, you can add the [`unsafe-hashes`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) keyword to your strict CSP to allow them. This is somewhat unsafe, but much safer than allowing all inline JavaScript.

If you are unable to get a strict CSP to work, an allowlist-based CSP is much better than none, and a CSP like `default-src https:` still provides some protection, disabling unsafe inline/`eval()` and only allowing loading of resources (images, fonts, scripts, etc.) over HTTPS.

> [!WARNING]
> If at all possible, avoid including unsafe sources inside your CSP. Examples include:
>
> - `unsafe-inline`.
> - `data:` URIs inside `script-src`, `object-src`, or `default-src`.
> - Overly broad sources or form submission targets.

If you are unable to use the `Content-Security-Policy` header, pages can instead include a [`<meta http-equiv="Content-Security-Policy" content="…">`](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md) element. This should be the first [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element that appears inside the document [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md).

### Report-only CSPs

Before implementing any actual CSP with the `Content-Security-Policy` header, you are advised to first test it out using the [`Content-Security-Policy-Report-Only`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md) HTTP header. This allows you to see if any violations would have occurred with that policy.

Sites should use the [`report-to`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-report-to--5bc75a2aa4.md) and [`report-uri`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/report-uri) [reporting directives](https://developer.mozilla.org/en-US/docs/Glossary/Reporting_directive). These cause the browser to [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) JSON reports about CSP violations to endpoints (specified in the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header in the case of `report-to`). This allows CSP violations to be caught and repaired quickly.

> [!NOTE]
> The `report-to` directive is preferred over the deprecated `report-uri` directive. However, both are still needed because `report-to` does not yet have full cross-browser support.

## See also

- [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md)
- [Cross-site scripting (XSS)](Web-Security-Attacks-XSS--a8a80c2560.md)
- [CSP evaluator](https://csp-evaluator.withgoogle.com/)
