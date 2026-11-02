---
title: MDN — IntegrityViolationReport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IntegrityViolationReport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ecab6314ea9dc40d8365314b5e51bd03fd2a690a66d64b2daf537cfab7381c39
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1000
---

# MDN — IntegrityViolationReport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md) · [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) · [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) · [Request: destination property](Web-API-Request-destination--0e9848a408.md) · [Request: mode property](Web-API-Request-mode--ccf8750b05.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IntegrityViolationReport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/integrityviolationreport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/integrityviolationreport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReportingObserver.ReportingObserver.options_parameter.types_property.integrity-violation`
- spec-urls: `https://w3c.github.io/webappsec-subresource-integrity/#report-violations`

## Reference text

The `IntegrityViolationReport` dictionary of the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) represents a report that is generated when a document violates its [Integrity Policy](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md).

Reports of this type can be observed from within a page using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md), and a serialized version can be sent to a [reporting server endpoint](Web-API-Reporting_API--f9fe17ef41.md).

## Instance properties

- `body`
  - : The body of the report.
    This is an object with the following properties:
    - `blockedURL`
      - : A string representing the URL of the resource blocked by an enforced integrity policy (or just reported for a [`reportOnly`](#reportonly) policy).
    - `documentURL`
      - : A string representing the URL of the document that is attempting to load the resource.
    - `destination`
      - : A string indicating the [`Request.destination`](Web-API-Request-destination--0e9848a408.md) of the resource that was blocked.
        This can currently only be `"script"`.
    - `reportOnly`
      - : A boolean: `false` if the policy was enforced, and `true` if the violation was only reported.
        The values indicate that the policy was set with [Integrity-Policy](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md) and [Integrity-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy-Report-Only--2154acc5c1.md), respectively.

- `type`
  - : The string `"integrity-violation"` indicating that this is an integrity violation report.
- `url`
  - : A string representing the URL of the document that generated the report.

## Description

Integrity Policy violations are reported when a document attempts to load a resource that does not meet the [Subresource Integrity](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md) guarantees of a policy set using either the [Integrity-Policy](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md) or [Integrity-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy-Report-Only--2154acc5c1.md) HTTP headers.

Specifically, a report is sent when a document attempts to load a [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) resource (or other [request destination](Web-API-Request-destination--0e9848a408.md) listed in the policy) that does not have valid integrity metadata, or to make a request in [no-cors](Web-API-Request-mode--ccf8750b05.md) mode.

You can monitor for integrity violation reports within the page that sets the policy using the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md).
To do this you create a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object to listen for reports, passing a callback method and an (optional) `options` property specifying the types of reports that you want to report on.
The callback method is then called with reports of the requested types, passing a report object.
For integrity violations, the object will be an `IntegrityViolationReport` instance (which has the [`type`](#type) property set to `"integrity-violation"`).

The structure of a typical report is shown below.
Note that we can see the URL of both the page that had its policy violated (`url`), the document that attempted to load the resource (`body.documentURL`), and the resource that was blocked from loading (`body.blockedURL`).
We can also see that the report was due to loading a script, and that it was triggered by a violation that was enforced (and not just reported).

```json
{
  "type": "integrity-violation",
  "url": "https://url-of-page-attempting-to-load-resource-in-violation",
  "body": {
    "documentURL": "https://localhost:8443/",
    "blockedURL": "https://url-of-blocked-resource.js",
    "destination": "script",
    "reportOnly": false
  }
}
```

Violation reports may also be sent as a JSON object in a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request to one or more configured [reporting server endpoints](Web-API-Reporting_API--f9fe17ef41.md).
Reporting server endpoint names are specified in the [`endpoints` list](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md) when setting [Integrity-Policy](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md) or [Integrity-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy-Report-Only--2154acc5c1.md).
Valid endpoint names and their mapping to a particular URL are defined using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header.

The structure of the server report is almost exactly the same as `IntegrityViolationReport`, except that it additionally includes `age` and `user_agent` fields.

```json
{
  "age": "176279",
  "body": {
    "documentURL": "https://localhost:8443/",
    "blockedURL": "https://url-of-blocked-resource.js",
    "destination": "script",
    "reportOnly": false
  },
  "type": "integrity-violation",
  "url": "https://url-of-page-attempting-to-load-resource-in-violation",
  "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"
}
```

## Examples

### Using the `ReportingObserver` interface

This example shows how you can obtain Integrity Policy violation reports using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md).

First we set a page's integrity policy using the [Integrity-Policy](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md).
The policy below reports and blocks resource loading of any [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element or [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md) object that does not specify an `integrity` attribute, or when a script resource is requested in [no-cors](Web-API-Request-mode--ccf8750b05.md) mode.
Note that for this example we're only interested in reporting the violations using the API, so we're omitting the reporting endpoints:

```http
Integrity-Policy: blocked-destinations=(script)
```

Next, we'll assume that our page includes the following element to load a script.
Because we want to trigger a violation, it omits the `integrity` attribute used to check the script matches our expected version.
We could also omit the `cross-origin` attribute so the request is sent in `no-cors` mode.

```html
<script
  src="https://example.com/example-framework.js"
  crossorigin="anonymous"></script>
```

> [!NOTE]
> A script that complies with the policy might look like this:
>
> ```html
> [Embedded interactive content — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/IntegrityViolationReport)
> ```

To observe violations within the page, we construct a new [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object to listen for reports with the type `"integrity-violation"`, passing a callback that will receive and log the reports.
This code needs to be loaded before the script that causes the violation, in the same page:

```js
const observer = new ReportingObserver(
  (reports, observer) => {
    reports.forEach((violation) => {
      console.log(violation);
      console.log(JSON.stringify(violation));
    });
  },
  {
    types: ["integrity-violation"],
    buffered: true,
  },
);

observer.observe();
```

Above, we log each violation report object and a JSON-string version of the object, which might look similar to the object below.

```json
{
  "type": "integrity-violation",
  "url": "https://example.com",
  "body": {
    "documentURL": "https://example.com",
    "blockedURL": "https://example.com/example-framework.js",
    "destination": "script",
    "reportOnly": false
  }
}
```

### Sending a report to a reporting endpoint

Configuring a web page to send an Integrity Policy violation report to a [reporting server endpoint](Web-API-Reporting_API--f9fe17ef41.md) is very similar to the previous example.

The main difference is that we need to specify one or more reporting endpoints where we want the reports to be sent, using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) response header, and then reference these in the `endpoints` field when setting the policy.

You can see this below, where we first define two endpoints — `integrity-endpoint` and `backup-integrity-endpoint` — and then reference them in our policy:

```http
Reporting-Endpoints: integrity-endpoint=https://example.com/integrity, backup-integrity-endpoint=https://report-provider.example/integrity
Integrity-Policy: blocked-destinations=(script), endpoints=(integrity-endpoint, backup-integrity-endpoint)
```

We can trigger a violation by loading an external script from the page that does not meet the subresource integrity guidelines.
Just to differ from the previous example, here we send the request in `no-cors` mode:

```html
<script
  src="https://example.com/example-framework.js"
  integrity="sha384-oqVuAfXRKap7fdgcCY5uykM6+R9GqQ8K/uxy9rx7HNQlGYl1kPzQho1wx4JwY8wC"></script>
```

The violation report will then be sent to the indicated endpoint as a JSON file.
As you can see from the example below, the `type` is `"integrity-violation"` and the `body` property is a serialization of this `IntegrityViolationReport` object:

The report in this case would look the same as our JSON report in the previous example.

```json
{
  "type": "integrity-violation",
  "url": "https://example.com",
  "body": {
    "documentURL": "https://example.com",
    "blockedURL": "https://example.com/example-framework.js",
    "destination": "script",
    "reportOnly": false
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntegrityViolationReport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntegrityViolationReport)

## See also

- [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md)
- [Integrity-Policy](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md)
- [Integrity-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy-Report-Only--2154acc5c1.md)
- [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [Integrity Policy](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md) in [Subresource Integrity](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md)
- [Reporting API](Web-API-Reporting_API--f9fe17ef41.md)
