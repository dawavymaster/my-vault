---
title: 'MDN — Content-Security-Policy: upgrade-insecure-requests directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/upgrade-insecure-requests
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fcbb9db39bade0cb4b950bd01011e8c316d19b1066f1365c631628f3dac3bb7a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 279
---

# MDN — Content-Security-Policy: upgrade-insecure-requests directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) · [Content-Security-Policy-Report-Only header](Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md) · [Strict-Transport-Security header](Web-HTTP-Reference-Headers-Strict-Transport-Security--38513622aa.md) · [Upgrade-Insecure-Requests header](Web-HTTP-Reference-Headers-Upgrade-Insecure-Requests--44287906a8.md) · [Mixed content](../web-security/Web-Security-Defenses-Mixed_content--f806bcc768.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/upgrade-insecure-requests) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/upgrade-insecure-requests/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/upgrade-insecure-requests/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-csp-directive`
- browser-compat: `http.headers.Content-Security-Policy.upgrade-insecure-requests`

## Reference text

The HTTP [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) (CSP)
**`upgrade-insecure-requests`** directive instructs user
agents to treat all of a site's insecure URLs (those served over HTTP) as though they
have been replaced with secure URLs (those served over HTTPS). This directive is
intended for websites with large numbers of insecure legacy URLs that need to be
rewritten.

The `upgrade-insecure-requests` directive will not ensure that users
visiting your site via links on third-party sites will be upgraded to HTTPS for the
top-level navigation and thus does not replace the
[Strict-Transport-Security](Web-HTTP-Reference-Headers-Strict-Transport-Security--38513622aa.md) ([HSTS](https://developer.mozilla.org/en-US/docs/Glossary/HSTS)) header, which
should still be set with an appropriate `max-age` to ensure that users are
not subject to SSL stripping attacks.

## Syntax

```http
Content-Security-Policy: upgrade-insecure-requests;
```

## Examples

### Using the HTTP header

```http
Content-Security-Policy: upgrade-insecure-requests;
```

### Using the HTML meta element

```html
<meta
  http-equiv="Content-Security-Policy"
  content="upgrade-insecure-requests" />
```

With the above header set on a domain example.com that wants to migrate from HTTP to
HTTPS, non-navigational insecure resource requests are automatically upgraded
(first-party as well as third-party requests).

```html
<img src="http://example.com/image.png" />
<img src="http://not-example.com/image.png" />
```

These URLs will be rewritten before the request is made, meaning that no insecure
requests will hit the network. Note that, if the requested resource is not actually
available via HTTPS, the request will fail without any fallback to HTTP.

```html
<img src="https://example.com/image.png" />
<img src="https://not-example.com/image.png" />
```

Navigational upgrades to third-party resources brings a significantly higher potential
for breakage, these are not upgraded:

```html
<a href="https://example.com/">Home</a>
<a href="http://not-example.com/">Home</a>
```

### Finding insecure requests

With the help of the [Content-Security-Policy-Report-Only](Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md) header and
the [MDN CSP — report-uri](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/upgrade-insecure-requests) directive, you can set-up an enforced policy and a reported
policy like this:

```http
Content-Security-Policy: upgrade-insecure-requests; default-src https:
Content-Security-Policy-Report-Only: default-src https:; report-uri /endpoint
```

That way, you still upgrade insecure requests on your secure site, but only the
monitoring policy is violated and reports insecure resources to your endpoint.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/upgrade-insecure-requests)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/upgrade-insecure-requests)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [Upgrade-Insecure-Requests](Web-HTTP-Reference-Headers-Upgrade-Insecure-Requests--44287906a8.md) header
- [Strict-Transport-Security](Web-HTTP-Reference-Headers-Strict-Transport-Security--38513622aa.md) ([HSTS](https://developer.mozilla.org/en-US/docs/Glossary/HSTS)) header
- [Mixed content](../web-security/Web-Security-Defenses-Mixed_content--f806bcc768.md)
