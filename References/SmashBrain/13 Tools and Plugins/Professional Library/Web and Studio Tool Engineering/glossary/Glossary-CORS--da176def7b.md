---
title: MDN — CORS
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/CORS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 83bd636aa8ee3089d233bad0c2e088c9a23b0fc72b0278702752edf2d1094131
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 274
---

# MDN — CORS

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP header](Glossary-HTTP_header--5ed89960de.md) · [Resource timing](../web-api/Web-API-Performance_API-Resource_timing--1b80352855.md) · [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) · [Access-Control-Allow-Credentials header](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Credentials--d058f663e6.md) · [Access-Control-Allow-Headers header](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Headers--a9125fc65f.md) · [Access-Control-Allow-Origin header](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/CORS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/cors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/cors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**CORS** (Cross-Origin Resource Sharing) is a system, consisting of transmitting [HTTP headers](Glossary-HTTP_header--5ed89960de.md), that determines whether browsers block frontend JavaScript code from accessing responses for cross-origin requests.

The [same-origin security policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) forbids cross-origin access to resources. But CORS gives web servers the ability to say they want to opt into allowing cross-origin access to their resources.

## CORS headers

- [Access-Control-Allow-Origin](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md)
  - : Indicates whether the response can be shared.
- [Access-Control-Allow-Credentials](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Credentials--d058f663e6.md)
  - : Indicates whether or not the response to the request can be exposed when the credentials flag is true.
- [Access-Control-Allow-Headers](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Headers--a9125fc65f.md)
  - : Used in response to a preflight request to indicate which HTTP headers can be used when making the actual request.
- [Access-Control-Allow-Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Methods)
  - : Specifies the method or methods allowed when accessing the resource in response to a preflight request.
- [Access-Control-Expose-Headers](../web-http/Web-HTTP-Reference-Headers-Access-Control-Expose-Headers--a0a75a1127.md)
  - : Indicates which headers can be exposed as part of the response by listing their names.
- [Access-Control-Max-Age](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Max-Age)
  - : Indicates how long the results of a preflight request can be cached.
- [Access-Control-Request-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Headers)
  - : Used when issuing a preflight request to let the server know which HTTP headers will be used when the actual request is made.
- [Access-Control-Request-Method](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Method)
  - : Used when issuing a preflight request to let the server know which [HTTP method](../web-http/Web-HTTP-Reference-Methods--8deb07e25e.md) will be used when the actual request is made.
- [Origin](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md)
  - : Indicates where a fetch originates from.
- [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin)
  - : Specifies origins that are allowed to see values of attributes retrieved via features of the [Resource Timing API](../web-api/Web-API-Performance_API-Resource_timing--1b80352855.md), which would otherwise be reported as zero due to cross-origin restrictions.

## See also

- [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [Cross-origin resource sharing](https://en.wikipedia.org/wiki/Cross-origin_resource_sharing) on Wikipedia
- [Fetch specification](https://fetch.spec.whatwg.org/)
