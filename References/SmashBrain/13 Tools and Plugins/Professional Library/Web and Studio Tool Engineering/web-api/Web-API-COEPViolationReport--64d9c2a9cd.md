---
title: MDN — COEPViolationReport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/COEPViolationReport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0a3cff86981a56fec0b56e6b160df78d3965621b5033384bc34ba7950414c47d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1103
---

# MDN — COEPViolationReport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) · [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) · [Request: destination property](Web-API-Request-destination--0e9848a408.md) · [`crossorigin` HTML attribute](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/COEPViolationReport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/coepviolationreport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/coepviolationreport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReportingObserver.ReportingObserver.options_parameter.types_property.coep`
- spec-urls: `['https://html.spec.whatwg.org/multipage/browsers.html#embedder-policy-checks', 'https://html.spec.whatwg.org/multipage/browsers.html#coep']`

## Reference text

The `COEPViolationReport` dictionary of the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) represents a report generated when a document violates its [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) (COEP).

Reports of this type can be observed from within a page using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md), or a serialized version can be sent to a [reporting server endpoint](Web-API-Reporting_API--f9fe17ef41.md).

## Instance properties

- `body`
  - : The body of the report.
    This is an object with the following properties:
    - `type`
      - : A string representing the cause of the violation that triggered the report.
        This can have one of the following values:
        - `"corp"`
          - : A document with [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) set to [`require-corp`](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) attempted to load a cross-origin sub-resource that does not explicitly allow itself to be embedded (by setting an appropriate [Cross-Origin-Resource-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md)).
        - `"navigation"`
          - : An [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) in a document that has either COEP `require-corp` or `credentialless` directives loads a document that:
            - Has neither the COEP `require-corp` nor `credentialless` directive
            - Is cross-origin with the embedding document, and does not have a CORP header that allows embedding in the parent
        - `"worker initialization"`
          - : A dedicated worker created by a document with either the COEP `require-corp` or `credentialless` directives tries to load a worker script with neither of these set.

    - `blockedURL`
      - : A string containing the URL of the resource that was blocked from loading by an enforced COEP violation.
    - `destination` [Upstream template: non-standard_inline]
      - : A string indicating the _destination_ of the blocked resource.
        This can have one of the values of [`Request.destination`](Web-API-Request-destination--0e9848a408.md).
    - `disposition`
      - : A string indicating whether the violation was enforced or only reported.
        This can have one of the following values:
        - `"enforce"`
          - : The violation caused loading of the embedded resource to be blocked.
            This is set for violations of policies set with [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md).
        - `"reporting"`
          - : The violation was reported without blocking the resource from loading.
            This is set for violations of policies set with [Cross-Origin-Embedder-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy-Report-On--e296e395e0.md).

- `type`
  - : The string `"coep"`, indicating that this is a COEP violation report.

- `url`
  - : A string representing the URL of the document that generated the report.

## Description

A document's policies for loading and embedding cross-origin resources that are requested in `no-cors` mode are configured and enforced using the [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) HTTP header, and may also be reported but not enforced using the [Cross-Origin-Embedder-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy-Report-On--e296e395e0.md) header.

COEP policy violations may be reported whenever a policy set by those headers blocks (or would block) the loading of a resource.

You can monitor for COEP violation reports within the page that sets the policy using the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md).
To do this you create a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object to listen for reports, passing a callback method and an (optional) `options` property specifying the types of reports that you want to report on.
The callback method is then called with reports of the requested types, passing a report object.
For COEP violations, the object will be a `COEPViolationReport` (which has the [`type`](#type) property set to `"coep"`).

The structure of a typical report is shown below.
Note that we can see the URL of both the page that had its policy violated (`url`) and the resource that was blocked from loading (`body.blockedURL`).
We can also see that the report was triggered by a `corp` violation, and from the `body.disposition` that it was enforced (and not just reported).

```json
{
  "type": "coep",
  "url": "https://url-of-page-attempting-to-load-resource-in-violation",
  "body": {
    "type": "corp",
    "blockedURL": "https://url-of-blocked-resource",
    "destination": "image",
    "disposition": "enforce"
  }
}
```

Violation reports may also be sent as a JSON object in a `POST` to a configured [reporting server endpoint](Web-API-Reporting_API--f9fe17ef41.md).
The reporting server endpoint name is specified in the [`report-to`](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) policy directive of the [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) or [Cross-Origin-Embedder-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy-Report-On--e296e395e0.md) header.
Valid endpoint names and their mapping to a particular URL are defined using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header.

The structure of the server report is almost exactly the same as `COEPViolationReport`, except that it additionally includes `age` and `user_agent` fields.

```json
[
  {
    "age": 967132,
    "body": {
      "blockedURL": "https://url-of-resource-that-was-blocked",
      "destination": "image",
      "disposition": "enforce",
      "type": "corp"
    },
    "type": "coep",
    "url": "https://url-of-document-that-generated-report",
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
  }
]
```

## Examples

### Using the `ReportingObserver` interface

This example shows how you can obtain COEP violation reports using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md).

First consider the case where we have an HTML file hosted on the origin `https://example.com`, which includes an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element that sets as its source the (cross-origin) resource `some-image.png`.
Since the element does not set the [`crossorigin`](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) attribute, it will be requested in `no-cors` mode.
By default, if `some-image.png` is not served with the [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) header, this request will succeed.

```html
<img src="https://another-example.com/some-image.png" />
```

In order to ensure that the document only loads cross-origin resources that indicate that they are safe to load in our document origin, we can set the [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) header with the [`require-corp`](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) directive as shown:

```http
Cross-Origin-Embedder-Policy: require-corp
```

This header enforces that all resources must be served with the [Cross-Origin-Resource-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md) header and a value of `cross-origin` in order to be loaded into the document's origin (`https://example.com`).
Provided the server hosting `some-image.png` doesn't set the header, we don't need to do anything else to trigger a COEP violation.

To observe violations within the page, we construct a new [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object to listen for reports with the type `"coep"`, passing a callback that will receive and log the reports.
This code needs to be loaded before the script that causes the violation:

```js
const options = {
  types: ["coep"],
  buffered: true,
};

const observer = new ReportingObserver((reports, observer) => {
  reports.forEach((violation) => {
    console.log(violation);
    console.log(JSON.stringify(violation));
  });
}, options);

observer.observe();
```

Above, we log each violation report object and a JSON-string version of the object, which might look similar to the object below.
Note that the `type` is `"coep"`.

```json
{
  "type": "coep",
  "url": "https://example.com",
  "body": {
    "type": "corp",
    "blockedURL": "https://another-example.com/some-image.png",
    "destination": "image",
    "disposition": "enforce"
  }
}
```

The same report could be generated using [Cross-Origin-Embedder-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy-Report-On--e296e395e0.md), except that the [disposition](#disposition) would be reported as `"reporting"`.

### Sending a report to a reporting endpoint

Configuring a web page to send a COEP report to a [reporting server endpoint](Web-API-Reporting_API--f9fe17ef41.md) is almost the same as the previous example.
The only difference is that we need to specify a reporting endpoint where we want the reports to be sent, using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) response header, and then reference these in the `report-to` parameter when setting the policy.

You can see this below, where we define the endpoint named `coep-endpoint` and then reference it in our policy:

```http
Reporting-Endpoints: coep-endpoint="https://some-example.com/coep"
Cross-Origin-Embedder-Policy: require-corp; report-to="coep-endpoint"
```

The violation report will then be sent as a JSON object in a `POST` to the endpoint referenced by `coep-endpoint`.

The report object has the same structure as returned from the `ReportingObserver` callback except for the addition of `age` and `user_agent` properties.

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

The same report would be generated if we set [Cross-Origin-Embedder-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy-Report-On--e296e395e0.md) in the same way, except that the [disposition](#disposition) would be set to `"reporting"`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/COEPViolationReport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/COEPViolationReport)

## See also

- [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md)
- [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md)
- [Cross-Origin-Embedder-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy-Report-On--e296e395e0.md)
- [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [Reporting API](Web-API-Reporting_API--f9fe17ef41.md)
- [The Reporting API](https://developer.chrome.com/docs/capabilities/web-apis/reporting-api) (developer.chrome.com)
