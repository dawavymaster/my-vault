---
title: 'MDN — ReportingObserver: ReportingObserver() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver/ReportingObserver
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f602adf6c5c4cffec7aef9bd65ad46ec9a4534c32b91b54c3bdcefc0cd1c653e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 358
---

# MDN — ReportingObserver: ReportingObserver() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [COEPViolationReport](Web-API-COEPViolationReport--64d9c2a9cd.md) · [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) · [CrashReport](Web-API-CrashReport--677af37428.md) · [DeprecationReport](Web-API-DeprecationReport--10c80b0a3b.md) · [IntegrityViolationReport](Web-API-IntegrityViolationReport--74067010c1.md) · [InterventionReport](Web-API-InterventionReport--852efd79ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver/ReportingObserver) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/reportingobserver/reportingobserver/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/reportingobserver/reportingobserver/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.ReportingObserver.ReportingObserver`

## Reference text

*[worker availability: see upstream page]*

The **`ReportingObserver()`** constructor of the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) creates a new [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object instance, which can be used to collect and access reports.

## Syntax

```js-nolint
new ReportingObserver(callback)
new ReportingObserver(callback, options)
```

### Parameters

- `callback`
  - : A callback function that runs when the observer starts to collect reports (i.e., via [ReportingObserver.observe()](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver/observe)).
    The callback function is given two parameters:
    - `reports`
      - : A sequence of objects representing the reports collected in the observer's report queue.

        Report objects are expected to have the following properties:
        - `body`
          - : An object representing the body of the report.
            The structure of the report (in particular of its body), depends on its [`type`](#type).
        - `type`
          - : A string indicating the type of the report.
            For information on report types see [`options.types`](#types) below.
        - `url`
          - : A string representing the URL of the document that generated the report.

    - `observer`
      - : A reference to the same `ReportingObserver` object, allowing for recursive report collection, and so on.

- `options` *[optional]*
  - : An object allowing you to set the options for creating the object.
    The available options are:
    - `types`
      - : An array of strings representing the types of report to be collected by this observer.
        Available types include:
        - `coep`
          - : Violations of the site's [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) (COEP).
            Reports are [COEPViolationReport](Web-API-COEPViolationReport--64d9c2a9cd.md) instances.
        - `crash`
          - : Browser crash reports.
            Reports are [CrashReport](Web-API-CrashReport--677af37428.md) instances. Note that crash reports aren't retrievable via a `ReportingObserver` but can be sent to a server.
        - `csp-violation`
          - : Violations of the site's CSP policy.
            Reports are [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) instances.
        - `deprecation`
          - : Deprecated features used by the site.
            Reports are [DeprecationReport](Web-API-DeprecationReport--10c80b0a3b.md) instances.
        - `integrity-violation`
          - : Violations of the page's integrity policy.
            Reports are [IntegrityViolationReport](Web-API-IntegrityViolationReport--74067010c1.md) instances.
        - `intervention`
          - : Features blocked by the user agent, for example, if an ad significantly impacts page performance.
            Reports are [InterventionReport](Web-API-InterventionReport--852efd79ff.md) instances.
        - `permissions-policy-violation`
          - : Violations of the site's [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md).
            Reports are [PermissionsPolicyViolationReport](Web-API-PermissionsPolicyViolationReport--053492e4c7.md) instances.

        If this option is omitted, all supported types are collected.

    - `buffered`
      - : A boolean that defines whether the reports that were generated before the observer was able to be created should be observable (`true`) or not (`false`).

## Examples

### Display specific report types

This code shows how to create a `ReportingObserver` that could be used to observe [`deprecation`](#deprecation) and [`integrity-violation`](#integrity-violation) reports.

```js
const options = {
  types: ["deprecation", "integrity-violation"],
  buffered: true,
};

const observer = new ReportingObserver((reports, observer) => {
  reportBtn.onclick = () => displayReports(reports);
}, options);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver/ReportingObserver)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver/ReportingObserver)

## See also

- [Reporting API](Web-API-Reporting_API--f9fe17ef41.md)
