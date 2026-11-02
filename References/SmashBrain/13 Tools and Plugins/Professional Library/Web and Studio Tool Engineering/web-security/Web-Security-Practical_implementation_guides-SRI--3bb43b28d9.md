---
title: MDN — Subresource integrity (SRI) implementation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/SRI
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7c2a4bcbdd2df257372691220761525133a38416cdc529f32087bd5636d92ce3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 287
---

# MDN — Subresource integrity (SRI) implementation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<link>` HTML external resource link element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [Access-Control-Allow-Origin header](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) · [Subresource Integrity](Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md) · [Cross-Origin Resource Sharing (CORS) configuration](Web-Security-Practical_implementation_guides-CORS--193524dac6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/SRI) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/sri/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/sri/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[Subresource Integrity](Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md) (SRI) enables browsers to verify that resources they fetch (for example, from a CDN) are delivered without unexpected manipulation. It works by allowing you to provide a cryptographic hash that the fetched resource must match.

## Problem

If an attacker exploited a content delivery network (CDN) and modified the contents of JavaScript libraries hosted on that CDN, it would create vulnerabilities in all websites that use those libraries.

For example, JavaScript hosted on `library.org` that is loaded from `example.org` can access the entire contents of `example.org`. If an attacker modifies that hosted JavaScript to include malicious code, it could alter download links, deface the site, steal credentials, cause denial-of-service (DoS) attacks, and so on.

## Solution

Use SRI to lock an external JavaScript resource to its known contents at a specific point in time. This is verified by a base64-encoded cryptographic hash. Specify this hash in the `integrity` attribute when you load the resource.

If the file is modified after this point, the hash won't match, and supporting web browsers will refuse to load it.

SRI should be used when loading external JavaScript or stylesheet resources. The resources should be loaded over HTTPS.

Note that CDNs must use [Cross-Origin Resource Sharing (CORS)](Web-Security-Practical_implementation_guides-CORS--193524dac6.md) by setting the [`Access-Control-Allow-Origin`](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) header.

## Examples

Load jQuery 2.1.4 from its CDN:

```html
<script
  src="https://code.jquery.com/jquery-2.1.4.min.js"
  integrity="sha384-R4/ztc4ZlRqWjqIuvf6RX5yb/v90qNGx6fS48N0tRxiGkqveZETq72KgDVJCp2TC"
  crossorigin="anonymous"></script>
```

Load AngularJS 1.4.8 from its CDN:

```html
<script
  src="https://ajax.googleapis.com/ajax/libs/angularjs/1.4.8/angular.min.js"
  integrity="sha384-r1y8TJcloKTvouxnYsi4PJAx+nHNr90ibsEn3zznzDzWBN9X3o3kbHLSgcIPtzAp"
  crossorigin="anonymous"></script>
```

Generate a hash yourself:

```bash
$ curl -s https://ajax.googleapis.com/ajax/libs/angularjs/1.4.8/angular.min.js | \
    openssl dgst -sha384 -binary | \
    openssl base64 -A

r1y8TJcloKTvouxnYsi4PJAx+nHNr90ibsEn3zznzDzWBN9X3o3kbHLSgcIPtzAp
```

## See also

- [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md)
- [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md)
- [SRI Hash Generator](https://srihash.org/) on `srihash.org`: Generates the required [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements for you, and informs you if the CDN lacks CORS support.
