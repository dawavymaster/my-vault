---
title: MDN — Content-Security-Policy-Report-Only header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0eb533aea9223a82b11c13c345725ce0d402c420498dd3b4d379e954ed75f072
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 348
---

# MDN — Content-Security-Policy-Report-Only header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSPViolationReport](../web-api/Web-API-CSPViolationReport--bd0d585391.md) · [ReportingObserver](../web-api/Web-API-ReportingObserver--8ef4273e0e.md) · [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [Content Security Policy (CSP)](Web-HTTP-Guides-CSP--5295cefa75.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy-report-only/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy-report-only/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Content-Security-Policy-Report-Only`

## Reference text

The HTTP **`Content-Security-Policy-Report-Only`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) helps to monitor Content Security Policy (CSP) violations and their effects without enforcing the security policies.
This header allows you to test or repair violations before a specific [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) is applied and enforced.

The CSP [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only) directive must be specified for reports to be sent: if not, the operation won't have any effect.

Violations of the policy may be reported using the [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md).
Reports can be observed in the page for which the policy is being enforced, using a [`ReportingObserver`](../web-api/Web-API-ReportingObserver--8ef4273e0e.md), and sent to server endpoints defined in a [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP response header and selected using the CSP [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only) directive.
For more information see [CSPViolationReport](../web-api/Web-API-CSPViolationReport--bd0d585391.md).

For more information, see our [Content Security Policy (CSP)](Web-HTTP-Guides-CSP--5295cefa75.md) guide.

> [!NOTE]
> The header can also be used with the deprecated [MDN CSP — report-uri](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only) directive (this is being replaced by [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only)).
> The usage and resulting report syntax is slightly different; see the [MDN CSP — report-uri](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only) topic for more details.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
    <tr>
      <th colspan="2" scope="row">
        This header is not supported inside a [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element.
      </th>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy-Report-Only: <policy-directive>; …; <policy-directive>; report-to <endpoint-name>
```

## Directives

The `Content-Security-Policy-Report-Only` header supports all [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) directives except `sandbox`, which is ignored.

> [!NOTE]
> The CSP [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only) directive should be used with this header or it will have no effect.

## Examples

### Using Content-Security-Policy-Report-Only to send CSP reports

To use the [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only) directive, you first need to define a corresponding endpoint using the [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) response header.
In the example below, we define a single endpoint named `csp-endpoint`.

```http
Reporting-Endpoints: csp-endpoint="https://example.com/csp-reports"
```

We can then define the destination of the report using [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only) and [MDN CSP — report-uri](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only), as shown below.
Note that this particular report would be triggered if the page loaded resources insecurely, or from inline code.

```http
Content-Security-Policy-Report-Only: default-src https:;
  report-uri /csp-report-url/;
  report-to csp-endpoint;
```

> [!NOTE]
> The `report-to` directive is preferred over the deprecated `report-uri`, but we declare both because `report-to` does not yet have full cross-browser support.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- CSP [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only) directive
- [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [CSPViolationReport](../web-api/Web-API-CSPViolationReport--bd0d585391.md)
- CSP [MDN CSP — report-uri](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only) directive *[deprecated]*
- [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md).
