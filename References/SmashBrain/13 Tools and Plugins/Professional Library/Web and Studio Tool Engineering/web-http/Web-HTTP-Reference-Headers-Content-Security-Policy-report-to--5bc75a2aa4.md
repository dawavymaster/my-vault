---
title: 'MDN — Content-Security-Policy: report-to directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/report-to
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b8fc811b93e1b458b9ab57054cfc065503c1d569b114a9266c197862693e0775
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 331
---

# MDN — Content-Security-Policy: report-to directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSPViolationReport](../web-api/Web-API-CSPViolationReport--bd0d585391.md) · [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) · [Content-Security-Policy-Report-Only header](Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md) · [Content-Type header](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/report-to) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/report-to/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/report-to/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-csp-directive`
- browser-compat: `http.headers.Content-Security-Policy.report-to`

## Reference text

The `Content-Security-Policy` **`report-to`** directive indicates the name of the endpoint that the browser should use for reporting CSP violations.

If a CSP violation occurs, a report is generated that contains a serialized [CSPViolationReport](../web-api/Web-API-CSPViolationReport--bd0d585391.md) object instance.
This report is sent to the URL that corresponds to the endpoint name, using the generic mechanisms defined in the [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md).

The server must separately provide the mapping between endpoint names and their corresponding URLs in the [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP response header.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">CSP version</th>
      <td>3</td>
    </tr>
    <tr>
      <th scope="row">Directive type</th>
      <td>[Reporting directive](https://developer.mozilla.org/en-US/docs/Glossary/Reporting%20directive)</td>
    </tr>
    <tr>
      <th colspan="2" scope="row">
        This directive is not supported in the [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element.
      </th>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy: …; report-to <endpoint_name>
```

`<endpoint_name>` is the name of an endpoint provided by the [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP response header.
It can also be the name of a group that is provided by the server in the [Report-To](Web-HTTP-Reference-Headers-Content-Security-Policy-report-to--5bc75a2aa4.md) *[deprecated]* HTTP response header.

### Violation report syntax

A CSP violation report is a JSON-serialized [CSPViolationReport](../web-api/Web-API-CSPViolationReport--bd0d585391.md) object, with a `type` property that has a value of `"csp-violation"`.
Reports are sent to the target endpoint(s) via a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) operation with a [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) of `application/reports+json`.

The JSON for a single report might look like this:

```json
{
  "age": 53531,
  "body": {
    "blockedURL": "inline",
    "columnNumber": 39,
    "disposition": "enforce",
    "documentURL": "https://example.com/csp-report",
    "effectiveDirective": "script-src-elem",
    "lineNumber": 121,
    "originalPolicy": "default-src 'self'; report-to csp-endpoint-name",
    "referrer": "https://www.google.com/",
    "sample": "console.log(\"lo\")",
    "sourceFile": "https://example.com/csp-report",
    "statusCode": 200
  },
  "type": "csp-violation",
  "url": "https://example.com/csp-report",
  "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36"
}
```

## Usage notes

The `report-to` directive is intended to replace `report-uri`, and browsers that support `report-to` ignore the `report-uri` directive.
However, until `report-to` is broadly supported you can specify both directives as shown:

```http
Content-Security-Policy: …; report-uri https://endpoint.example.com; report-to endpoint_name
```

Note that other examples in this topic do not show `report-uri`.

## Examples

### Setting a CSP violation report endpoint

A server can define the mapping between endpoint names and URLs using the [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header in the HTTP response.
Any name can be used: here we've chosen `name-of-endpoint`.

```http
Reporting-Endpoints: name-of-endpoint="https://example.com/csp-reports"
```

The server can set this endpoint name as the target for sending CSP violation reports to using the `report-to` directive:

```http
Content-Security-Policy: default-src 'self'; report-to name-of-endpoint
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/report-to)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/report-to)

## See also

- [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [Content-Security-Policy-Report-Only](Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md)
- [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md)
