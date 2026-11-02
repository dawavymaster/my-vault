---
title: MDN — Cross-Origin-Embedder-Policy (COEP) header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2dfedd8af4994590856996fd4d1dd2e05d119955d64cdf74c97cff843fda7585
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1268
---

# MDN — Cross-Origin-Embedder-Policy (COEP) header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [COEPViolationReport](../web-api/Web-API-COEPViolationReport--64d9c2a9cd.md) · [HTMLScriptElement: crossOrigin property](../web-api/Web-API-HTMLScriptElement-crossOrigin--0e449a8ec8.md) · [Performance: now() method](../web-api/Web-API-Performance-now--d52a9670c0.md) · [ReportingObserver](../web-api/Web-API-ReportingObserver--8ef4273e0e.md) · [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md) · [Request: mode property](../web-api/Web-API-Request-mode--ccf8750b05.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/cross-origin-embedder-policy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/cross-origin-embedder-policy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Cross-Origin-Embedder-Policy`

## Reference text

The HTTP **`Cross-Origin-Embedder-Policy`** (COEP) [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) configures the current document's policy for loading and embedding cross-origin resources that are requested in `no-cors` mode.

Note that the embedding policy for requests made in `cors` mode are controlled by [CORS](Web-HTTP-Guides-CORS--171fb169f5.md).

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
Cross-Origin-Embedder-Policy: <token>; <parameter>
```

### Directives

The header should only be set with just one token and an optional `report-to` endpoint.
Setting the header more than once or with multiple tokens is equivalent to setting `unsafe-none`.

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

## Description

The policy for whether a particular resource is embeddable cross-site may be defined for that resource using the [Cross-Origin-Resource-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md) (CORP) header in a response to a `no-cors` fetch, or using [CORS](Web-HTTP-Guides-CORS--171fb169f5.md).
If neither of these policies are set, then by default, resources can be loaded or embedded into a document as though they had a CORP value of `cross-origin` (meaning that they _can_ be loaded cross origin).

The **`Cross-Origin-Embedder-Policy`** allows you to require that CORP headers be set, in responses to `no-cors` requests, in order to load cross-site resources into the current document.
You can also set the policy to keep the default behavior, or to allow the resources to be loaded, but strip any credentials that might otherwise be sent.
The policy applies to loaded resources, and resources in [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s and nested frames.

> [!NOTE]
> The `Cross-Origin-Embedder-Policy` doesn't override or affect the embedding behavior for a resource for which CORP or CORS has been set.
> If CORP restricts a resource to being embedded only `same-origin`, it won't be loaded cross-origin into a resource — irrespective of the COEP value.

### Cross-origin isolation

COEP and CORS together ensure that the browser process only contains resources that have consented to be shared, or that contain no private data.
This is one of the conditions needed for a document to be [cross-origin isolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md).

### Violation reports

Violations of the policy may be reported using the [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md).
Reports can be observed in the page for which the policy is being set using a [`ReportingObserver`](../web-api/Web-API-ReportingObserver--8ef4273e0e.md), and sent to server endpoints defined in a [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP response header and selected using the [`report-to`](#report-to_endpoint_name) parameter.
For more information see [COEPViolationReport](../web-api/Web-API-COEPViolationReport--64d9c2a9cd.md).

## Examples

### Blocking and reporting when resources don't set CORP headers

This example shows a document that blocks loading of resources requested in [no-cors](../web-api/Web-API-Request-mode--ccf8750b05.md) mode that don't set an appropriate CORP header.

The document is an HTML file hosted on the origin `https://example.com`, and includes in its body an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element that sets as its source the (cross-origin) resource `some-image.png`.
Since the element does not have the [`cross-origin` attribute](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md), it will be requested in `no-cors` mode:

```html
<img src="https://another-example.com/some-image.png" />
```

The response header for the document sets the `Cross-Origin-Embedder-Policy` and [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) headers as shown below.
Since the `require-corp` directive is set, all cross-origin resources requested in `no-cors` mode must be served with the CORP header.
The `report-to` parameter specifies the name `"coep-endpoint"` as the name of the endpoint where reports should be sent, and `Reporting-Endpoints` specifies how that name maps to a particular URL.

```http
Reporting-Endpoints: coep-endpoint="https://some-example.com/coep"
Cross-Origin-Embedder-Policy: require-corp; report-to="coep-endpoint"
```

In order for the `some-image.png` to be loaded without triggering a violation, it would need to set [Cross-Origin-Resource-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md) to `cross-origin`.
If we omit the header or don't include it as `cross-origin`, a violation will occur.

The report sent in the report POST request will be similar to the JSON object shown below:

```json
[
  {
    "age": 717139,
    "body": {
      "blockedURL": "https://another-example.com/some-image.png",
      "destination": "image",
      "disposition": "enforce",
      "type": "corp"
    },
    "type": "coep",
    "url": "https://example.com",
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
  }
]
```

The `type` of the report is `coep`, and the `url` is the document in which the violation occurred.
The `body` of the report provides the URL of the blocked resource (`blockedURL`), its destination (`image`), the type of violation (`corp`), and that the report was for an enforced violation (`disposition`).

### Features that depend on cross-origin isolation

Certain features, such as access to [SharedArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) objects or using [Performance.now()](../web-api/Web-API-Performance-now--d52a9670c0.md) with unthrottled timers, are only available if your document is [cross-origin isolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md).

To use these features in a document, you will need to set the COEP header with a value of `require-corp` or `credentialless`, and the [Cross-Origin-Opener-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md) header to `same-origin`.
In addition the feature must not be blocked by [Permissions-Policy: cross-origin-isolated](Web-HTTP-Reference-Headers-Permissions-Policy-cross-origin-isolat--c95fe23493.md).

```http
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

You can use the [Window.crossOriginIsolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md) and [WorkerGlobalScope.crossOriginIsolated](../web-api/Web-API-WorkerGlobalScope-crossOriginIsolated--36936fa450.md) properties to check if the features are restricted in window and worker contexts, respectively:

```js
const myWorker = new Worker("worker.js");

if (crossOriginIsolated) {
  const buffer = new SharedArrayBuffer(16);
  myWorker.postMessage(buffer);
} else {
  const buffer = new ArrayBuffer(16);
  myWorker.postMessage(buffer);
}
```

### Avoiding COEP blockage with CORS

If you enable COEP using `require-corp` and want to embed a cross-origin resource that supports [CORS](Web-HTTP-Guides-CORS--171fb169f5.md), you will need to explicitly specify that it is requested in `cors` mode.

For example, to fetch an image declared in HTML from a third-party site that supports CORS, you can use the [`crossorigin`](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) attribute so that it is requested in `cors` mode:

```html
<img src="https://thirdparty.com/img.png" crossorigin />
```

You can similarly use the [`HTMLScriptElement.crossOrigin`](../web-api/Web-API-HTMLScriptElement-crossOrigin--0e449a8ec8.md) attribute or fetch with `{ mode: 'cors' }` to request a file in CORS mode using JavaScript.

If CORS is not supported for some images, a COEP value of `credentialless` can be used as an alternative to load the image without any explicit opt-in from the cross-origin server, at the cost of requesting it without cookies.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy)

## See also

- [Cross-Origin-Embedder-Policy-Report-Only](Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy-Report-On--e296e395e0.md)
- [Cross-Origin-Opener-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md)
- [Window.crossOriginIsolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md) and [WorkerGlobalScope.crossOriginIsolated](../web-api/Web-API-WorkerGlobalScope-crossOriginIsolated--36936fa450.md)
- [ReportingObserver](../web-api/Web-API-ReportingObserver--8ef4273e0e.md)
- [COEPViolationReport](../web-api/Web-API-COEPViolationReport--64d9c2a9cd.md)
- [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md)
- [Cross Origin Opener Policy](https://web.dev/articles/why-coop-coep#coep) in _Why you need "cross-origin isolated" for powerful features_ on web.dev (2020)
- [COOP and COEP explained: Artur Janc, Charlie Reis, Anne van Kesteren](https://docs.google.com/document/d/1zDlfvfTJ_9e8Jdc8ehuV4zMEu9ySMCiTGMS9y0GU92k/edit?tab=t.0) (2020)
