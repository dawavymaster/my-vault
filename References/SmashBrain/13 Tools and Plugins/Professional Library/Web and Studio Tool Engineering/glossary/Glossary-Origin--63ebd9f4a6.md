---
title: MDN — Origin
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Origin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0295cd5d661e64469f3305e0865988c8fcb8c650c403500bb44c16a491996d5f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 329
---

# MDN — Origin

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](Glossary-CORS--da176def7b.md) · [Site](Glossary-Site--1851054942.md) · [DOMImplementation: createDocument() method](../web-api/Web-API-DOMImplementation-createDocument--711e88138d.md) · [Content-Security-Policy: sandbox directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-sandbox--b91c991e44.md) · [Origin header](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md) · [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Origin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/origin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/origin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Web content's **origin** is defined by the _scheme_ (protocol), _hostname_ (domain), and _port_ of the [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL) used to access it. Two objects have the same origin only when the scheme, hostname, and port all match.

Some operations are restricted to same-origin content, and this restriction can be lifted using [CORS](Glossary-CORS--da176def7b.md).

## Opaque origin

An opaque origin is a special type of browser-internal value that obscures the true origin of a resource (opaque origins are always serialized as `null`). They are used by the browser to ensure resource isolation as they are never considered equal to any other origin — including other opaque origins.

Opaque origins are applied in cases where the true origin of a resource is sensitive, cannot be safely used for security checks, or does not exist.
A resource with an opaque origin will have its [Origin](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md) HTTP header in requests set to [`null`](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md).
It will also fail same-origin checks with any other resource, and hence be restricted to only those operations available to cross-origin resources.

Common cases where opaque origins are used include:

- A document within an iframe that has the [sandbox](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-sandbox--b91c991e44.md) attribute set, and does not include the `allow-same-origin` flag.
- `file:` URLs are usually treated as opaque origins so that files on the file system cannot read each other.
- Documents created programmatically using APIs like [DOMImplementation.createDocument()](../web-api/Web-API-DOMImplementation-createDocument--711e88138d.md).

## Examples

These are same origin because they have the same scheme (`http`) and hostname (`example.com`), and the different file path does not matter:

- `http://example.com/app1/index.html`
- `http://example.com/app2/index.html`

These are same origin because a server delivers HTTP content through port 80 by default:

- `http://example.com:80`
- `http://example.com`

These are not same origin because they use different schemes:

- `http://example.com/app1`
- `https://example.com/app2`

These are not same origin because they use different hostnames:

- `http://example.com`
- `http://www.example.com`
- `http://myapp.example.com`

These are not same origin because they use different ports:

- `http://example.com`
- `http://example.com:8080`

## See also

- [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)
- Related glossary terms:
  - [Site](Glossary-Site--1851054942.md)
- [HTML specification: origin](https://html.spec.whatwg.org/multipage/origin.html#origin)
