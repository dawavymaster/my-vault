---
title: MDN — Permissions-Policy-Report-Only header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy-Report-Only
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 67da4e164b3b05081937c0cb443c57a2b430a44478da2db9f18559df615d0785
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 320
upstream_status:
- experimental
---

# MDN — Permissions-Policy-Report-Only header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Geolocation](../web-api/Web-API-Geolocation--5ba49ca31a.md) · [PermissionsPolicyViolationReport](../web-api/Web-API-PermissionsPolicyViolationReport--053492e4c7.md) · [ReportingObserver](../web-api/Web-API-ReportingObserver--8ef4273e0e.md) · [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md) · [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy-Report-Only) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy-report-only/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy-report-only/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Permissions-Policy-Report-Only`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy-Report-Only)

The HTTP **`Permissions-Policy-Report-Only`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) provides a mechanism for website administrators to report on violations of a [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) without enforcing them.
This allows testing and fixing of [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) issues before a policy is deployed.

The syntax and behavior is exactly the same as for `Permissions-Policy` except:

- The policy is not enforced.
- Policy violation report objects ([PermissionsPolicyViolationReport](../web-api/Web-API-PermissionsPolicyViolationReport--053492e4c7.md)) have a `body.disposition` value of `"report"` instead of `"enforce"`.

See [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) for more information (most of its content has not been duplicated below).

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
# Single directive
Permissions-Policy-Report-Only: <directive>=<allowlist>

# Single directive with reporting endpoint
Permissions-Policy-Report-Only: <directive>=<allowlist>;report-to=<endpoint>

# Multiple directives, with and without server reporting endpoints
Permissions-Policy-Report-Only: <directive>=<allowlist>, <directive>=<allowlist>;report-to=<endpoint>, ...
```

## Examples

### Basic usage

SecureCorp Inc. wants to disable the [Geolocation](../web-api/Web-API-Geolocation--5ba49ca31a.md) API in its application.
Before rolling out the policy using `Permissions-Policy`, it adds the `Permissions-Policy-Report-Only` and [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) headers as shown below:

```http
Reporting-Endpoints: geo_endpoint="https://example.com/reports"
Permissions-Policy-Report-Only: geolocation=();report-to=geo_endpoint
```

By specifying `geolocation=()` for the origin list, it is a violation for any browsing context to access geolocation (this includes `<iframe>`s), regardless of origin.
The `report-to` parameter indicates that reports will be sent to the endpoint named `geo_endpoint`.
The mapping between `geo_endpoint` and the URL where reports are to be sent is provided in `Reporting-Endpoints`.

A violation occurs when a page attempts to use the blocked feature, for example:

```js
navigator.geolocation.getCurrentPosition(
  () => {},
  () => {},
);
```

The [report payload](../web-api/Web-API-Reporting_API--f9fe17ef41.md) sent to the endpoint will have the same structure as the JSON sample shown below.
This is the same as a report for `Permissions-Policy` except for the value of `body.disposition`.

```json
[
  {
    "age": 48512,
    "body": {
      "columnNumber": 29,
      "disposition": "report", // A violation that is reported but not enforced
      "lineNumber": 44,
      "message": "Permissions policy violation: geolocation access has been blocked because of a permissions policy applied to the current document.",
      "featureId": "geolocation",
      "sourceFile": "https://example.com/"
    },
    "type": "permissions-policy-violation",
    "url": "https://example.com/",
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36"
  }
]
```

> [!NOTE]
> Chrome's server-side serialization of violation reports uses `policyId` rather than [`featureId`](../web-api/Web-API-PermissionsPolicyViolationReport--053492e4c7.md) for the feature name in the `body` of a server report.
> The [PermissionsPolicyViolationReport](../web-api/Web-API-PermissionsPolicyViolationReport--053492e4c7.md) returned by a [`ReportingObserver`](../web-api/Web-API-ReportingObserver--8ef4273e0e.md) follows the specification.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy-Report-Only)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy-Report-Only)

## See also

- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
- [Document.featurePolicy](https://developer.mozilla.org/en-US/docs/Web/API/Document/featurePolicy) and [FeaturePolicy](https://developer.mozilla.org/en-US/docs/Web/API/FeaturePolicy)
- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [Referrer-Policy](Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md)
- [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [PermissionsPolicyViolationReport](../web-api/Web-API-PermissionsPolicyViolationReport--053492e4c7.md)
- [ReportingObserver](../web-api/Web-API-ReportingObserver--8ef4273e0e.md)
- [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md)
