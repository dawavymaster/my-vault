---
title: MDN — CSPViolationReport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0b71e07021b3aeab2c44edabb373c068c6c7779a1420f0fb7b13c739f911f158
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1047
---

# MDN — CSPViolationReport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSPViolationReport: blockedURL property](Web-API-CSPViolationReport-blockedURL--fcadfd5343.md) · [CSPViolationReport: columnNumber property](Web-API-CSPViolationReport-columnNumber--a62cc9185f.md) · [CSPViolationReport: disposition property](Web-API-CSPViolationReport-disposition--7a9ec756f6.md) · [CSPViolationReport: documentURL property](Web-API-CSPViolationReport-documentURL--0d683a68a2.md) · [CSPViolationReport: effectiveDirective property](Web-API-CSPViolationReport-effectiveDirective--4c7bb9469f.md) · [CSPViolationReport: lineNumber property](Web-API-CSPViolationReport-lineNumber--a51fcd88b1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cspviolationreport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cspviolationreport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReportingObserver.ReportingObserver.options_parameter.types_property.csp-violation`

## Reference text

The `CSPViolationReport` dictionary of the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) represents a report that is generated when a document violates its [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md).

Reports of this type can be observed from within a page using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md), and a serialized version can be sent to [reporting server endpoints](Web-API-Reporting_API--f9fe17ef41.md).

## Instance properties

- `body`
  - : The body of the report.
    This is an object with the following properties:
    - [blockedURL](Web-API-CSPViolationReport-blockedURL--fcadfd5343.md)
      - : A string representing either the type or the URL of the resource that was blocked because it violates the CSP.
    - [columnNumber](Web-API-CSPViolationReport-columnNumber--a62cc9185f.md)
      - : The character position in the line of the script at which the violation occurred.
    - [disposition](Web-API-CSPViolationReport-disposition--7a9ec756f6.md)
      - : A string indicating whether the violation was enforced or only reported.
        This can have the value `"enforce"` for violations of policies set with [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md), or `"reporting"` for policies set with [Content-Security-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md).
    - [documentURL](Web-API-CSPViolationReport-documentURL--0d683a68a2.md)
      - : A string representing the URL of the document or worker in which the violation was found.
    - [effectiveDirective](Web-API-CSPViolationReport-effectiveDirective--4c7bb9469f.md)
      - : A string representing the directive whose enforcement uncovered the violation.
    - [lineNumber](Web-API-CSPViolationReport-lineNumber--a51fcd88b1.md)
      - : The line number in the script at which the violation occurred.
    - [originalPolicy](Web-API-CSPViolationReport-originalPolicy--81ed01ca83.md)
      - : A string containing the policy whose enforcement uncovered the violation.
    - [referrer](Web-API-CSPViolationReport-referrer--8eeeefe3a6.md)
      - : A string representing the URL for the referrer of the resources whose policy was violated, or `null`.
    - [sample](Web-API-CSPViolationReport-sample--00dcd50e53.md)
      - : A string representing a sample of the resource that caused the violation, usually the first 40 characters.
        This will only be populated if the resource is an inline script, event handler, or style — external resources causing a violation will not generate a sample.
    - [sourceFile](Web-API-CSPViolationReport-sourceFile--f8508d9fd5.md)
      - : If the violation occurred as a result of a script, this will be the URL of the script; otherwise, it will be `null`.
        Both `columnNumber` and `lineNumber` should have non-null values if this property is not `null`.
    - [statusCode](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/statusCode)
      - : A number representing the HTTP status code of the document or worker in which the violation occurred.

- `type`
  - : The string `"csp-violation"`, indicating that this is a CSP violation report.
- `url`
  - : A string representing the URL of the document that generated the report.

## Description

CSP violation reports may be created when a webpage attempts to load a resource that violates a [CSP](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) set using the [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) or [Content-Security-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md) HTTP headers.

You can monitor for CSP violation reports within the page that sets the policy using the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md).
To do this you create a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object to listen for reports, passing a callback method and an (optional) `options` property specifying the types of reports that you want to report on.
The callback method is then called with reports of the requested types, passing a report object.
For CSP violations, the object will be a `CSPViolationReport` instance (which has the [`type`](#type) property set to `"csp-violation"`).

The structure of a typical report is shown below.
Note that we can see the URL of both the page that had its policy violated (`url`), the document that attempted to load the resource (`body.documentURL`) and the resource that was blocked from loading (`body.blockedURL`).
We can also see that the violation was caused by the page attempting to load a script element with a source from another origin, which violated the `body.originalPolicy`, and that the violation was enforced (and not just reported).

```json
{
  "type": "csp-violation",
  "url": "https://url-of-page-enforcing-policy",
  "body": {
    "sourceFile": null,
    "lineNumber": null,
    "columnNumber": null,
    "documentURL": "https://url-of-document-attempting-to-load-resource-in-violation",
    "referrer": "",
    "blockedURL": "https://url-of-blocked-resource.js",
    "effectiveDirective": "script-src-elem",
    "originalPolicy": "default-src 'self';",
    "sample": "",
    "disposition": "enforce",
    "statusCode": 200
  }
}
```

Violation reports may also be sent as a JSON object in a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request to one or more configured [reporting server endpoints](Web-API-Reporting_API--f9fe17ef41.md).
Reporting server endpoint names are specified in the [`report-to`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-report-to--5bc75a2aa4.md) policy directive of the [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) or [Content-Security-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md) header.
Valid endpoint names and their mapping to a particular URL are defined using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header.

> [!NOTE]
> CSP violation reports sent by the Reporting API, when an endpoint is specified using the CSP [`report-to`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-report-to--5bc75a2aa4.md) directive, are similar (but not identical) to the "CSP report" [JSON objects](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/report-uri#violation_report_syntax) sent when endpoints are specified using the [`report-uri`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/report-uri) directive.
> The Reporting API and `report-to` directive are intended to replace the older report format and the `report-uri` directive.

The structure of the server report is almost exactly the same as `CSPViolationReport`, except that it additionally includes `age` and `user_agent` fields.

```json
{
  "age": "176279",
  "type": "csp-violation",
  "url": "https://url-of-page-enforcing-policy",
  "body": {
    "sourceFile": null,
    "lineNumber": null,
    "columnNumber": null,
    "documentURL": "https://url-of-document-attempting-to-load-resource-in-violation",
    "referrer": "",
    "blockedURL": "https://url-of-blocked-resource.js",
    "effectiveDirective": "script-src-elem",
    "originalPolicy": "default-src 'self';",
    "sample": "",
    "disposition": "enforce",
    "statusCode": 200
  },
  "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"
}
```

## Examples

### Using the `ReportingObserver` interface

You can obtain a `CSPViolationReport` object by configuring your page so that a CSP violation will occur.
In this example, we will set our CSP to only allow content from the site's own origin, and then attempt to load a script from `apis.google.com`, which is an external origin.

First, we will set our [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) header in the HTTP response:

```http
Content-Security-Policy: default-src 'self';
```

or in the HTML [`<meta>`](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element:

```html
<meta http-equiv="Content-Security-Policy" content="default-src 'self'" />
```

Then, we will attempt to load an external script:

```html
<!-- This should generate a CSP violation -->
<script src="https://apis.google.com/js/platform.js"></script>
```

Finally, we will create a new [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object to listen for CSP violations (this will need to be loaded from the same location, before the script that causes the violation).

```js
const observer = new ReportingObserver(
  (reports, observer) => {
    reports.forEach((violation) => {
      console.log(violation);
      console.log(JSON.stringify(violation));
    });
  },
  {
    types: ["csp-violation"],
    buffered: true,
  },
);

observer.observe();
```

Above we log each violation report object and a JSON-string version of the object, which might look similar to the object below.
Note that the report is an instance of the `CSPViolationReport` and the `type` is `"csp-violation"`.

```json
{
  "type": "csp-violation",
  "url": "http://127.0.0.1:9999/",
  "body": {
    "sourceFile": null,
    "lineNumber": null,
    "columnNumber": null,
    "documentURL": "http://127.0.0.1:9999/",
    "referrer": "",
    "blockedURL": "https://apis.google.com/js/platform.js",
    "effectiveDirective": "script-src-elem",
    "originalPolicy": "default-src 'self';",
    "sample": "",
    "disposition": "enforce",
    "statusCode": 200
  }
}
```

### Sending a CSP violation report

Configuring a web page to send a CSP violation report is similar to the previous example.
As before, you need to configure your page so that there is a violation.

In addition, you also need to specify the endpoint(s) where the report will be sent.
A server specifies endpoints using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) response header: these must be secure URLs (HTTPS).
The CSP [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport) directive is then used to specify that a particular endpoint is used for reporting CSP violations:

```http
Reporting-Endpoints: csp-endpoint="https://example.com/csp-report-to"
Content-Security-Policy: default-src 'self'; report-to csp-endpoint
```

As before, we can trigger a violation by loading an external script from a location that is not allowed by our CSP header:

```html
<!-- This should generate a CSP violation -->
<script src="https://apis.google.com/js/platform.js"></script>
```

The violation report will then be sent to the indicated endpoint as a JSON file.
As you can see from the example below, the `type` is `"csp-violation"` and the `body` property is a serialization of the `CSPViolationReport` object:

```json
[
  {
    "age": 53531,
    "body": {
      "blockedURL": "inline",
      "columnNumber": 59,
      "disposition": "enforce",
      "documentURL": "https://example.com/csp-report-to",
      "effectiveDirective": "script-src-elem",
      "lineNumber": 1441,
      "originalPolicy": "default-src 'self'; report-to csp-endpoint",
      "referrer": "https://www.google.com/",
      "sample": "",
      "sourceFile": "https://example.com/csp-report-to",
      "statusCode": 200
    },
    "type": "csp-violation",
    "url": "https://example.com/csp-report-to",
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36"
  }
]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport)

## See also

- [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md)
- [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [Content-Security-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md)
- [SecurityPolicyViolationEvent](Web-API-SecurityPolicyViolationEvent--c28da44321.md)
- [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [Reporting API](Web-API-Reporting_API--f9fe17ef41.md)
