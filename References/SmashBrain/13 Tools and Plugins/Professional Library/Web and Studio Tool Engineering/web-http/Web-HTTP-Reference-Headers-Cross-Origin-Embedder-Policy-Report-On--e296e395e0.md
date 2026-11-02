---
title: MDN — Cross-Origin-Embedder-Policy-Report-Only (COEP) header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy-Report-Only
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 501881932e05b181138caf0403577b4de434ad3b465b9eea566237516c7c2aae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 524
---

# MDN — Cross-Origin-Embedder-Policy-Report-Only (COEP) header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [COEPViolationReport](../web-api/Web-API-COEPViolationReport--64d9c2a9cd.md) · [ReportingObserver](../web-api/Web-API-ReportingObserver--8ef4273e0e.md) · [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md) · [Request: mode property](../web-api/Web-API-Request-mode--ccf8750b05.md) · [RequestInit](../web-api/Web-API-RequestInit--7425107633.md) · [Window: crossOriginIsolated property](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy-Report-Only) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/cross-origin-embedder-policy-report-only/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/cross-origin-embedder-policy-report-only/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Cross-Origin-Embedder-Policy`

## Reference text

The HTTP **`Cross-Origin-Embedder-Policy-Report-Only`** (COEP) [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) configures the current document's _report-only_ policy for loading and embedding cross-origin resources that are requested in `no-cors` mode.

The header allows website administrators to report on resources that would be blocked by [Cross-Origin-Embedder-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md), without preventing them from being loaded.
This allows for a softer rollout of enforcement.

Violations of the policy may be reported using the [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md).
Reports can be observed in the page for which the policy is being set using a [`ReportingObserver`](../web-api/Web-API-ReportingObserver--8ef4273e0e.md), and sent to server endpoints defined in a [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP response header, and selected using the [`report-to`](#report-to_endpoint_name) parameter.
For more information see [COEPViolationReport](../web-api/Web-API-COEPViolationReport--64d9c2a9cd.md).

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
Cross-Origin-Embedder-Policy-Report-Only: <token>; <parameter>
```

### Directives

The header should only be set with just one token and a `report-to` endpoint.

Setting the header more than once or with multiple tokens is equivalent to setting `unsafe-none`.
Omitting `report-to` makes the header functionally inert.

The `<token>` value can be one of:

- `unsafe-none`
  - : Allows the document to load cross-origin resources requested in `no-cors` mode **without** giving explicit permission through the [Cross-Origin-Resource-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md) header.
    This is the default value.

- `require-corp`
  - : A document can only load resources requested in `no-cors` mode from the same origin, or resources that have explicitly set the [Cross-Origin-Resource-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md) header to a value that allows it to be embedded.

    Cross-origin resource loading will be blocked by COEP unless:
    - The resource is requested in `no-cors` mode and the response includes a [Cross-Origin-Resource-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md) header that allows it to be loaded into the document origin.
    - The resource is requested in `cors` mode; for example, in HTML using the [`crossorigin`](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) attribute, or in JavaScript by making a request with [`{mode="cors"}`](../web-api/Web-API-RequestInit--7425107633.md).
      Note that requests made in `cors` mode won't be blocked by COEP or trigger COEP violations, but must still be permitted by CORS.

- `credentialless`
  - : A document can load cross-origin resources that are requested in [`no-cors` mode](../web-api/Web-API-Request-mode--ccf8750b05.md) **without** an explicit permission via the [Cross-Origin-Resource-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md) header.
    In this case requests are sent without credentials: cookies are omitted in the request, and ignored in the response.

    The cross-origin loading behavior for other [request modes](../web-api/Web-API-Request-mode--ccf8750b05.md) is the same as for [`require-corp`](#require-corp).
    For example, a cross-origin resource requested in `cors` mode must support (and be permitted by) CORS.

The `<parameter>` is optional, and can be one of:

- `report-to <endpoint_name>` *[optional]*
  - : The `<endpoint_name>` is the name of the endpoint to which policy violations will be sent.
    The mapping between the name and a particular endpoint is defined separately in the [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP header.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy-Report-Only)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy-Report-Only)

## See also

- [Cross-Origin-Embedder-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md)
- [Cross-Origin-Opener-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md)
- [Window.crossOriginIsolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md) and [WorkerGlobalScope.crossOriginIsolated](../web-api/Web-API-WorkerGlobalScope-crossOriginIsolated--36936fa450.md)
- [ReportingObserver](../web-api/Web-API-ReportingObserver--8ef4273e0e.md)
- [COEPViolationReport](../web-api/Web-API-COEPViolationReport--64d9c2a9cd.md)
- [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md)
- [Cross Origin Opener Policy](https://web.dev/articles/why-coop-coep#coep) in _Why you need "cross-origin isolated" for powerful features_ on web.dev (2020)
- [COOP and COEP explained: Artur Janc, Charlie Reis, Anne van Kesteren](https://docs.google.com/document/d/1zDlfvfTJ_9e8Jdc8ehuV4zMEu9ySMCiTGMS9y0GU92k/edit?tab=t.0) (2020)
