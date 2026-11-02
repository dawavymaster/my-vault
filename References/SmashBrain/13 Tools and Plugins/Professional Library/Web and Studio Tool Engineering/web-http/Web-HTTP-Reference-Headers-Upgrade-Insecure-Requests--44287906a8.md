---
title: MDN — Upgrade-Insecure-Requests header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade-Insecure-Requests
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17ae739fe82d83eed34b643fa6dfeafa444e5b777838a1e4e0491adbc18a537c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — Upgrade-Insecure-Requests header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content Security Policy (CSP)](Web-HTTP-Guides-CSP--5295cefa75.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) · [Vary header](Web-HTTP-Reference-Headers-Vary--c428ade074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade-Insecure-Requests) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/upgrade-insecure-requests/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/upgrade-insecure-requests/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Upgrade-Insecure-Requests`

## Reference text

The HTTP **`Upgrade-Insecure-Requests`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) sends a signal to the server indicating the client's preference for an encrypted and authenticated response, and that the client can successfully handle the [MDN CSP — upgrade-insecure-requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade-Insecure-Requests) [CSP](Web-HTTP-Guides-CSP--5295cefa75.md) directive.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Upgrade-Insecure-Requests: <boolean>
```

## Directives

- `<boolean>`
  - : `1` indicates 'true' and is the only valid value for this field.

## Examples

### Using Upgrade-Insecure-Requests

A client's request signals to the server that it supports the upgrade mechanisms of [MDN CSP — upgrade-insecure-requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade-Insecure-Requests):

```http
GET / HTTP/1.1
Host: example.com
Upgrade-Insecure-Requests: 1
```

The server can now redirect to a secure version of the site. A [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header can be used so that the site isn't served by caches to clients that don't support the upgrade mechanism.

```http
Location: https://example.com/
Vary: Upgrade-Insecure-Requests
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade-Insecure-Requests)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade-Insecure-Requests)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- CSP [MDN CSP — upgrade-insecure-requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade-Insecure-Requests) directive
- [HTTP Caching: Vary](Web-HTTP-Guides-Caching--c7a858d8c2.md) and [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header
