---
title: MDN — Integrity-Policy-Report-Only header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Integrity-Policy-Report-Only
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 86ddce09b206e544cad393b84e671ec78e30aaaa24aeca29b4130b89fdb1577b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 415
---

# MDN — Integrity-Policy-Report-Only header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IntegrityViolationReport](../web-api/Web-API-IntegrityViolationReport--74067010c1.md) · [ReportingObserver](../web-api/Web-API-ReportingObserver--8ef4273e0e.md) · [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md) · [Request: destination property](../web-api/Web-API-Request-destination--0e9848a408.md) · [Request: mode property](../web-api/Web-API-Request-mode--ccf8750b05.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Integrity-Policy-Report-Only) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/integrity-policy-report-only/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/integrity-policy-report-only/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Integrity-Policy-Report-Only`

## Reference text

The HTTP **`Integrity-Policy-Report-Only`** response header allows website administrators to report on resources that the user agent loads that would violate [Subresource Integrity](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md) guarantees if the integrity policy was enforced (using the [Integrity-Policy](Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md) header).

Violations of the policy may be reported using the [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md).
Reports can be observed in the page for which the policy is being enforced, using a [`ReportingObserver`](../web-api/Web-API-ReportingObserver--8ef4273e0e.md), and sent to server endpoints defined in a [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP response header and selected using the [`endpoints`](#endpoints) field.
For more information see [IntegrityViolationReport](../web-api/Web-API-IntegrityViolationReport--74067010c1.md).

The header allows developers to test [integrity policies](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md) and fix any content issues before eventually deploying an [Integrity-Policy](Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md) header to enforce the policy.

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
Integrity-Policy-Report-Only: blocked-destinations=(<destination>),sources=(<source>),endpoints=(<endpoint>)
```

The header values are defined as structured field dictionaries with the following keys:

- `blocked-destinations`
  - : A list of [request destinations](../web-api/Web-API-Request-destination--0e9848a408.md) that must include valid integrity metadata.
    Allowed values are:
    - `script`
      - : Script resources.
    - `style`
      - : Stylesheet resources.

- `sources` *[optional]*
  - : A list of integrity sources that must include integrity metadata.
    Allowed values are:
    - `inline`
      - : The integrity metadata source is inline to the content, such as the [integrity attribute](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/integrity).
        This is the default.

        As this is the default and only value, omitting `sources` is equivalent to specifying `sources=(inline)`.

- `endpoints` *[optional]*
  - : A list of [reporting endpoint names](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) that indicate where reports will be sent.
    The reporting endpoints must be defined in a [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header.

## Examples

### Reporting when scripts lack integrity metadata

This example shows a document that reports to a server endpoint when any [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) (or `HTMLScriptElement`) does not specify an `integrity` attribute, or when a script resource is requested in [no-cors](../web-api/Web-API-Request-mode--ccf8750b05.md) mode.

Note that the `integrity-endpoint` used in `Integrity-Policy-Report-Only` is defined in the [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header.

```http
Reporting-Endpoints: integrity-endpoint=https://example.com/integrity, backup-integrity-endpoint=https://report-provider.example/integrity
Integrity-Policy-Report-Only: blocked-destinations=(script), endpoints=(integrity-endpoint backup-integrity-endpoint)
```

The [report payload](../web-api/Web-API-Reporting_API--f9fe17ef41.md) might look like this.
Note that the `body.reportOnly` property is `true`, because this report was triggered by a violation of `Integrity-Policy-Report-Only`.

```json
{
  "age": "176279",
  "type": "integrity-violation",
  "url": "https://example.com",
  "body": {
    "documentURL": "https://example.com",
    "blockedURL": "https://example.com/main.js",
    "destination": "script",
    "reportOnly": "true"
  },
  "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Integrity-Policy-Report-Only)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Integrity-Policy-Report-Only)

## See also

- [Integrity-Policy](Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md)
- [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [ReportingObserver](../web-api/Web-API-ReportingObserver--8ef4273e0e.md)
- [IntegrityViolationReport](../web-api/Web-API-IntegrityViolationReport--74067010c1.md)
- [Integrity Policy](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md) in [Subresource Integrity](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md)
- [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md)
