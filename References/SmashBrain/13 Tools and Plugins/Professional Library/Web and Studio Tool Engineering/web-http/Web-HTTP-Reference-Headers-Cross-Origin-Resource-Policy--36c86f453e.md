---
title: MDN — Cross-Origin-Resource-Policy (CORP) header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Resource-Policy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4ac0125a6d285f89ff77d9aa4b1f605dfa14803bc6aec24980fe2481c72f06dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
---

# MDN — Cross-Origin-Resource-Policy (CORP) header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RequestInit](../web-api/Web-API-RequestInit--7425107633.md) · [Access-Control-Allow-Origin header](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) · [Cross-Origin-Embedder-Policy (COEP) header](Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) · [Cross-Origin Resource Policy (CORP) implementation](../web-security/Web-Security-Practical_implementation_guides-CORP--9c3d4b0c80.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Resource-Policy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/cross-origin-resource-policy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/cross-origin-resource-policy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Cross-Origin-Resource-Policy`

## Reference text

The HTTP **`Cross-Origin-Resource-Policy`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) (CORP) indicates that the browser should block [`no-cors`](../web-api/Web-API-RequestInit--7425107633.md) cross-origin or cross-site requests to the given resource.

It specifies resource owner's policy for what sites/origins should be allowed to load this resource.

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
Cross-Origin-Resource-Policy: same-site | same-origin | cross-origin
```

### Directives

- `same-site`
  - : Resources can only be loaded from the same site.

- `same-origin`
  - : Resources can only be loaded from the same origin.

- `cross-origin`
  - : Resources can be loaded by any other origin/website.

## Examples

For more examples, see https://resourcepolicy.fyi/.

### Disallowing cross-origin no-cors requests

The `Cross-Origin-Resource-Policy` header below will cause compatible user agents to disallow cross-origin no-cors requests:

```http
Cross-Origin-Resource-Policy: same-origin
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Resource-Policy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Resource-Policy)

## See also

- [Cross-Origin Resource Policy (CORP) explainer](../web-security/Web-Security-Practical_implementation_guides-CORP--9c3d4b0c80.md)
- [Consider deploying Cross-Origin Resource Policy](https://resourcepolicy.fyi/)
- [Cross-Origin-Embedder-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md)
- [Access-Control-Allow-Origin](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md)
