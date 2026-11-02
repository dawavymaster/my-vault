---
title: MDN — PermissionsPolicyViolationReport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PermissionsPolicyViolationReport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a69b6ac39db747b6e8e3ab6834aa4bf8a8e2977d87d147186aa97d4448fa19e0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 882
upstream_status:
- experimental
---

# MDN — PermissionsPolicyViolationReport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) · [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy header](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) · [Permissions-Policy-Report-Only header](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-Report-Only--e4e50edb6d.md) · [Reporting-Endpoints header](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PermissionsPolicyViolationReport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/permissionspolicyviolationreport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/permissionspolicyviolationreport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReportingObserver.ReportingObserver.options_parameter.types_property.permissions-policy-violation`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PermissionsPolicyViolationReport)

The `PermissionsPolicyViolationReport` dictionary of the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) represents a report that is generated when a document violates its [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).

Reports of this type can be observed from within a page using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md), and a serialized version can be sent to a reporting server endpoint.

## Instance properties

- `body`
  - : The body of the report.
    This is an object with the following properties:
    - `columnNumber`
      - : The character position in the line of the script at which the violation occurred, or `null` if not known.
    - `disposition`
      - : A string indicating whether the policy that was violated was enforced or only reported.
        This can have the value `"enforce"` for violations of policies set with [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md), and `report` for violations set with `Permissions-Policy-Report-Only`.
    - `featureId`
      - : A string representing the [Permissions Policy directive](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) that was violated (for example, `"geolocation"`).
    - `lineNumber`
      - : The line number in the script at which the violation occurred, or `null` if not known.
    - `message`
      - : A string containing a human-readable description of the violation.
    - `sourceFile`
      - : A string representing the URL of the script in which the violation occurred, or `null` if not known.
        Both `columnNumber` and `lineNumber` should have non-null values if this property is not `null`.

- `type`
  - : The string `"permissions-policy-violation"`, indicating that this is a Permissions Policy violation report.
- `url`
  - : A string representing the URL of the document that generated the report.

> [!NOTE]
> Chrome's server-side serialization uses `policyId` rather than `featureId` for the feature name in the body of a server report.
> For cross-browser compatibility, developers will need to process both fields in reporting endpoints.
> The report returned by a [`ReportingObserver`](Web-API-ReportingObserver--8ef4273e0e.md) follows the specification.

## Description

Permissions Policy violations are reported when a document attempts to use a browser feature that is blocked by its [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
The policy is set using the [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) HTTP header, or a `<meta http-equiv="permissions-policy">` element.
Violations of the policy may also be reported but not enforced using the [Permissions-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-Report-Only--e4e50edb6d.md) HTTP header, or a `<meta http-equiv="permissions-policy-report-only">` element.

You can monitor for Permissions-Policy violation reports within the page that sets the policy using the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md).
To do this you create a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object to listen for reports, passing a callback method and an (optional) `options` property specifying the types of reports that you want to report on.
The callback method is then called with reports of the requested types, passing a report object.
For `Permissions-Policy` or `Permissions-Policy-Report-Only` violations, the object will be a `PermissionsPolicyViolationReport` instance with `PermissionsPolicyViolationReport.type === "permissions-policy-violation"`.

The structure of a typical in-page report is shown below.
Note that we can see the URL of the page that had its policy violated (`url`), and from `body.featureId` we can see which feature was blocked.
The `body.disposition` field shows that the violation was enforced or only reported.

```json
{
  "type": "permissions-policy-violation",
  "url": "https://example.com/",
  "body": {
    "sourceFile": "https://example.com/",
    "lineNumber": 44,
    "columnNumber": 29,
    "featureId": "geolocation",
    "disposition": "enforce", // Policy was enforced!
    "message": "Permissions policy violation: geolocation access has been blocked because of a permissions policy applied to the current document."
  }
}
```

Violation reports may also be sent as a JSON object in a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request to the [reporting server endpoint](Web-API-Reporting_API--f9fe17ef41.md) indicated by name in a per-directive `report-to` parameter, with fallback to the [`default` reporting server endpoint](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) (if defined).
The reporting server endpoint and its mapping to a particular URL are set using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) response header.

The structure of the server report is almost exactly the same as `PermissionsPolicyViolationReport`, except that it additionally includes `age` and `user_agent` fields.

```json
[
  {
    "age": 48512,
    "body": {
      "columnNumber": 29,
      "disposition": "enforce",
      "lineNumber": 44,
      "message": "Permissions policy violation: geolocation access has been blocked because of a permissions policy applied to the current document.",
      "policyId": "geolocation",
      "sourceFile": "https://example.com/"
    },
    "type": "permissions-policy-violation",
    "url": "https://example.com/",
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36"
  }
]
```

## Examples

### Using the `ReportingObserver` interface

You can obtain a `PermissionsPolicyViolationReport` object by configuring your page to block a browser feature, and then attempting to use it.

In this example, we will block the Geolocation API for the current document using either the [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) HTTP header:

```http
Permissions-Policy: geolocation=()
```

Or equivalently via an HTML `<meta>` element:

```html
<meta http-equiv="permissions-policy" content="geolocation=()" />
```

Then we will attempt to use the Geolocation API:

```js
// This should generate a Permissions Policy violation
navigator.geolocation.getCurrentPosition(
  () => {},
  () => {},
);
```

Finally, we will create a new [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object to listen for Permissions Policy violations (this will need to be loaded before the code that triggers the violation).

```js
const observer = new ReportingObserver(
  (reports, observer) => {
    reports.forEach((violation) => {
      console.log(violation);
      console.log(JSON.stringify(violation));
    });
  },
  {
    types: ["permissions-policy-violation"],
    buffered: true,
  },
);

observer.observe();
```

Above we log each violation report object and a JSON-string version of the object, which might look similar to the object below.
Note that the `type` is `"permissions-policy-violation"` and `body.featureId` identifies the blocked feature.

```json
{
  "type": "permissions-policy-violation",
  "url": "https://example.com/",
  "body": {
    "sourceFile": "https://example.com/",
    "lineNumber": 44,
    "columnNumber": 29,
    "featureId": "geolocation",
    "disposition": "enforce",
    "message": "Permissions policy violation: geolocation access has been blocked because of a permissions policy applied to the current document."
  }
}
```

### Sending a Permissions Policy violation report to a reporting endpoint

This example shows how to configure reporting of `Permissions-Policy` violations to a server endpoint.

The response headers below block geolocation and define the reporting endpoint name for the feature as "geo_endpoint".
The [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP response header is used to define the URL of this endpoint name.

```http
Reporting-Endpoints: geo_endpoint="https://example.com/reports"
Permissions-Policy: geolocation=();report-to=geo_endpoint
```

> [!NOTE]
> To send all violation reports to the same endpoint we might instead define the [`"default"` reporting endpoint](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md):
>
> ```http
> Reporting-Endpoints: default="https://example.com/reports"
> Permissions-Policy: geolocation=()
> ```

As before, a violation is triggered by attempting to use a blocked feature:

```js
// This should generate a Permissions Policy violation
navigator.geolocation.getCurrentPosition(
  () => {},
  () => {},
);
```

The violation report will then be sent to the default endpoint as a JSON array.
Note that the `type` is `"permissions-policy-violation"` and the `body` property is a serialization of the `PermissionsPolicyViolationReport` object.

```json
[
  {
    "age": 48512,
    "body": {
      "columnNumber": 29,
      "disposition": "enforce",
      "lineNumber": 44,
      "message": "Permissions policy violation: geolocation access has been blocked because of a permissions policy applied to the current document.",
      "policyId": "geolocation", // Note: Chrome server-report version of featureId
      "sourceFile": "https://example.com/"
    },
    "type": "permissions-policy-violation",
    "url": "https://example.com/",
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36"
  }
]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PermissionsPolicyViolationReport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PermissionsPolicyViolationReport)

## See also

- [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md)
- [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md)
- [Permissions-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-Report-Only--e4e50edb6d.md)
- [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
- [Reporting API](Web-API-Reporting_API--f9fe17ef41.md)
