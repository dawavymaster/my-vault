---
title: MDN — Reporting API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Reporting_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 31d887ee3129a0da04de88b860ab796528e3661a18aba74554609426147f9af0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1461
---

# MDN — Reporting API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [COEPViolationReport](Web-API-COEPViolationReport--64d9c2a9cd.md) · [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) · [CrashReport](Web-API-CrashReport--677af37428.md) · [CrashReportContext](Web-API-CrashReportContext--c494f598bc.md) · [DeprecationReport](Web-API-DeprecationReport--10c80b0a3b.md) · [IntegrityViolationReport](Web-API-IntegrityViolationReport--74067010c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Reporting_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/reporting_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/reporting_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.ReportingObserver`
- spec-urls: `['https://w3c.github.io/reporting/#intro', 'https://w3c.github.io/webappsec-csp/#CSPViolationReport', 'https://wicg.github.io/crash-reporting/', 'https://wicg.github.io/deprecation-reporting/#deprecationreportbody', 'https://wicg.github.io/intervention-reporting/#intervention-report', 'https://html.spec.whatwg.org/multipage/browsers.html#embedder-policy-checks', 'https://html.spec.whatwg.org/multipage/browsers.html#coep']`

## Reference text

[MDN DefaultAPISidebar — Reporting API](https://developer.mozilla.org/en-US/docs/Web/API/Reporting_API)*[worker availability: see upstream page]*

The Reporting API provides a generic reporting mechanism for web applications to use to make reports available based on various platform features (for example [Content Security Policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md), [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md), or feature deprecation reports) in a consistent manner.

## Concepts and usage

There are several different features and problems on the web platform that generate information useful to web developers when they are trying to fix bugs or improve their websites in other ways. Such information can include:

- [Content Security Policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) violations.
- [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) violations.
- [Integrity-Policy](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md) violations.
- [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) violations.
- Deprecated feature usage (when you are using something that will stop working soon in browsers).
- Occurrence of crashes.
- Occurrence of user-agent interventions (when the browser blocks something your code is trying to do because it is deemed a security risk for example, or just plain annoying, like auto-playing audio).

The purpose of the Reporting API is to provide a consistent reporting mechanism that can be used to make such information available to developers in the form of reports represented by JavaScript objects.

Reports can be retrieved via JavaScript reporting observers or sent to a remote server endpoint.
The types of reports and the two reporting approaches are detailed in the sections below.

### Report types

Reports sent to reporting observers are instances of dictionary objects.
These all have `type`, `url`, and `body` properties, where the `type` indicates the type of report, and the `body` is specific to the report type.

Reports sent to reporting endpoints are essentially the same.
The only difference is that server reports are JSON serializations of the objects that have additional `user_agent` and `age` fields.

The following table lists the documented report types, their corresponding report dictionaries, and notes on the violation.
Note that, except for `crash` reports, which can't be observed in JavaScript (because the observing page has crashed), all the listed reports are visible in observers and can be sent to server endpoints.

| Type                           | Report object                                   | Notes                                                                                      |
| ------------------------------ | ----------------------------------------------- | ------------------------------------------------------------------------------------------ |
| `coep`                         | [COEPViolationReport](Web-API-COEPViolationReport--64d9c2a9cd.md)              | [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) (COEP) violations                           |
| `coop`                         | `COOPViolationReport`                           | [Cross-Origin-Opener-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md) (COOP) violations                             |
| `crash`                        | [CrashReport](Web-API-CrashReport--677af37428.md)                      | Browser crash reports                                                                      |
| `csp-violation`                | [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md)               | [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) violations                |
| `deprecation`                  | [DeprecationReport](Web-API-DeprecationReport--10c80b0a3b.md)                | Deprecated features used by the site.                                                      |
| `integrity-violation`          | [IntegrityViolationReport](Web-API-IntegrityViolationReport--74067010c1.md)         | [Integrity-Policy](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md) violations                                              |
| `intervention`                 | [InterventionReport](Web-API-InterventionReport--852efd79ff.md)               | Features blocked by the user agent, such as ads that significantly impact page performance |
| `permissions-policy-violation` | [PermissionsPolicyViolationReport](Web-API-PermissionsPolicyViolationReport--053492e4c7.md) | [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) violations                                            |

A list of the types is also is given in the [`options.types`](Web-API-ReportingObserver-ReportingObserver--c829a12962.md) parameter passed to the `ReportingObserver()` constructor.

### Reporting observers

Reports can be obtained via [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) objects created via JavaScript inside the website you are aiming to get reports on.
This method is not as failsafe as sending reports to the server because any page crash could stop you from retrieving the reports; it is, however, easier to set up, and more flexible.

A `ReportingObserver` object is created using the [ReportingObserver()](Web-API-ReportingObserver-ReportingObserver--c829a12962.md) constructor, which is passed two parameters:

- A callback function with two parameters — an array of the reports available in the observer's report queue and a copy of the same `ReportingObserver` object, which allows observation to be controlled directly from inside the callback. The callback runs when observation starts.
- An options dictionary that allows you to specify the [types](Web-API-ReportingObserver-ReportingObserver--c829a12962.md) of reports to collect, and whether reports generated before the observer was created should be observable (`buffered: true`).

Methods are then available on the observer to start collecting reports ([ReportingObserver.observe()](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver/observe)), retrieve the reports currently in the report queue ([ReportingObserver.takeRecords()](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver/takeRecords)), and disconnect the observer so it can no longer collect records ([ReportingObserver.disconnect()](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver/disconnect)).

### Reporting server endpoints

Reports can also be sent to remote _server endpoints_ by the user agent in a `POST` operation with a [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) of `application/reports+json`.
They are serializations of the corresponding dictionary for each [report type](#report_types).
For example, CSP violation reports are a serialization of a [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) object.

Reports sent to endpoints can be retrieved independently of the running of the websites they relate to, which is useful — a crash for example could bring down a website and stop anything running, but a report could still be obtained to give the developer some clues as to why it happened.

> [!NOTE]
> There is no absolute guarantee of report delivery — a report could still fail to be collected if a serious error occurs.

The [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP header is used to specify the name and URL for different endpoints that a user-agent has available to it for delivering reports.
The endpoints can then be specified within particular HTTP response headers to indicate the endpoint (or in some cases, endpoints) that associated reports will be delivered to.
Report types that don't have an associated HTTP header, such as `crash`, `deprecation`, and `intervention` reports, will usually send reports to the [`"default"` reporting endpoint](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) (this is just an endpoint named "default" specified using the `Reporting-Endpoints` header).

The mechanisms to specify server endpoints for each report type are listed below:

`coep`

- `report-to` parameter on [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) or [Cross-Origin-Embedder-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy-Report-On--e296e395e0.md)

`csp-violation`

- [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/API/Reporting_API) directive on [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) or [Content-Security-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md).

`integrity-violation`

- [`endpoints`](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md) field in [Integrity-Policy](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md) or [Integrity-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy-Report-Only--2154acc5c1.md)

`permissions-policy-violation`

- `report-to` parameter on [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) or [Permissions-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-Report-Only--e4e50edb6d.md)
- [`"default"` endpoint](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)

`crash`

- `crash-reporting` endpoint
- `default` endpoint.

`deprecation`

- `default` endpoint.

`intervention`

- `default` endpoint.

### Generating reports via WebDriver

The Reporting API spec also defines a Generate Test Report [WebDriver](../web-webdriver/Web-WebDriver--e0671e369c.md) extension, which allows you to simulate report generation during automation. Reports generated via WebDriver are observed by any registered `ReportingObserver` objects present in the loaded website. This is not yet documented.

## Interfaces

- [CrashReportContext](Web-API-CrashReportContext--c494f598bc.md)
  - : Provides methods enabling arbitrary data to be recorded for the current top-level browsing context, which is then added to a [CrashReport](Web-API-CrashReport--677af37428.md) and sent to a reporting endpoint when a browser crash occurs.
- [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md)
  - : An object that can be used to collect and access reports as they are generated.

### Related interfaces

- [SecurityPolicyViolationEvent](Web-API-SecurityPolicyViolationEvent--c28da44321.md)
  - : Represents the event object of a `securitypolicyviolation` event fired on an element, document, or worker when its CSP is violated.
    This is defined as part of the HTTP [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) specifications.

## Dictionaries

- [COEPViolationReport](Web-API-COEPViolationReport--64d9c2a9cd.md)
  - : Contains details of a [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) (COEP) violation.
- [CrashReport](Web-API-CrashReport--677af37428.md)
  - : Contains details of a browser crash.
- [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md)
  - : Contains details of a CSP violation.
    This is defined as part of the HTTP [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) specifications.
- [DeprecationReport](Web-API-DeprecationReport--10c80b0a3b.md)
  - : Contains details of deprecated web platform features that a website is using.
- [InterventionReport](Web-API-InterventionReport--852efd79ff.md)
  - : Contains details of an intervention report, which is generated when a request made by the website has been denied by the browser; e.g., for security reasons.
- [IntegrityViolationReport](Web-API-IntegrityViolationReport--74067010c1.md)
  - : Contains information about a resource that was blocked because it did not meet the Subresource Integrity guarantees required by its [Integrity-Policy](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md), or that would be blocked for report-only policies set using [Integrity-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Integrity-Policy-Report-Only--2154acc5c1.md).
    This is defined as part of the [Subresource Integrity](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md) specification.
- [PermissionsPolicyViolationReport](Web-API-PermissionsPolicyViolationReport--053492e4c7.md)
  - : Contains details of a [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) violation.

## Related HTTP Headers

These HTTP response headers define the endpoints where reports are sent.

- [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
  - : Sets the name and URL of reporting endpoints.
    These endpoints can be used in the `report-to` directive, which may be used with a number of HTTP headers including [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) or [Content-Security-Policy-Report-Only](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md).
- [Report-To](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-report-to--5bc75a2aa4.md) *[deprecated]*
  - : No longer part of the Reporting API but still supported by some browsers. This sets the name and URL of reporting endpoint groups, which may be used with a number of HTTP headers especially for [Network Error Logging](../web-http/Web-HTTP-Guides-Network_Error_Logging--0296d7d5c5.md) that has not yet been updated to support `Reporting-Endpoints`. Other Reporting API reports should use `Reporting-Endpoints` instead for better future support.

## Examples

### Reporting deprecated features

This example shows how to observe `"deprecation"` reports within a page that triggers them using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md).

Note we've chosen to display a `"deprecation"` report because it doesn't require that particular HTTP headers are set, and can therefore be run as an MDN live example.

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 200px;
  margin: 10px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

#### JavaScript

First we construct a new [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object to listen for reports with the type `"deprecation"`, passing a callback that will receive and log the reports.

```js
const options = {
  types: ["deprecation"],
  buffered: true,
};

const observer = new ReportingObserver((reports, observer) => {
  reports.forEach((report) => {
    log(JSON.stringify(report, null, 2));
  });
}, options);

// Start the observer
observer.observe();
```

We then call the following code which uses synchronous XHR (deprecated API).
Note that this is defined after the observer it triggers once the observer is running.

```js
const xhr = new XMLHttpRequest();
xhr.open("GET", "/", false); // false = synchronous (deprecated)
xhr.send();
```

#### Results

On browsers that support deprecation reports, a report should be displayed below.
Note that the `type` is `"deprecation"`.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Reporting_API)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Reporting_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Reporting_API)

## See also

- [Content Security Policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md)
- [`Permissions-Policy`](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md)
