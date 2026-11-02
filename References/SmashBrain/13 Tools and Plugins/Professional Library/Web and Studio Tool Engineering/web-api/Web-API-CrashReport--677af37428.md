---
title: MDN — CrashReport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CrashReport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 49df450a293c4ee050f50c5c2d79cc03daa54f61d91953d8b0867be72b2d3752
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 508
---

# MDN — CrashReport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CrashReportContext](Web-API-CrashReportContext--c494f598bc.md) · [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) · [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) · [Reporting-Endpoints header](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CrashReport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/crashreport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/crashreport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReportingObserver.ReportingObserver.options_parameter.types_property.crash`

## Reference text

The `CrashReport` dictionary of the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) represents a crash report.

> [!NOTE]
> It is not possible to retrieve crash reports using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) — the reports are only generated when the browser crashes, at which point the observer code isn't available to run.

## Instance properties

- `age`
  - : The age of the report in milliseconds.
- `type`
  - : The string `"crash"` indicating that this is a crash report.
- `url`
  - : A string representing the URL of the document that generated the report.
- `user_agent`
  - : The user agent string of the browser that generated the report.
- `body`
  - : The body of the report.
    This is an object with the following properties:
    - `crash_report_api` *[experimental]* *[optional]*
      - : An object containing the key-value pairs set via the [CrashReportContext.set()](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext/set) method, if any.
    - `is_top_level` *[experimental]*
      - : A boolean indicating whether the crashed document was a top-level document (`true`) or an embedded document (`false`).
    - `reason` *[experimental]* *[optional]*
      - : A string indicating the specific reason why the crash occurred, if known. Possible values are:
        - `oom`
          - : The page ran out of memory.
        - `unresponsive`
          - : The page was killed due to being unresponsive.
    - `stack` *[experimental]* *[optional]*
      - : A string representing the JavaScript call stack at the time of the crash. This is included if the `reason` is `unresponsive`, if the `Document-Policy` value for `include-js-call-stacks-in-crash-reports` in the document that crashed is `true`, and if the call stack was able to be recovered from the crashed document.
    - `visibility_state` *[experimental]*
      - : An enumerated value indicating whether the document is visible. This mirrors the value of the [Document.visibilityState](https://developer.mozilla.org/en-US/docs/Web/API/Document/visibilityState) property. Possible values are:
        - `visible`
          - : The document content is at least partially visible.
        - `hidden`
          - : The document content is completely hidden.

## Description

Crash reports containing arbitrary information can be sent to a server endpoint using the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) .
This is useful because we can store detailed diagnostic information throughout the lifetime of an application and use the reports to debug crashes more effectively.

The diagnostic information is stored in a special key-value store that can be manipulated using the document's [CrashReportContext](Web-API-CrashReportContext--c494f598bc.md) object.
This is accessed via the [Window.crashReport](https://developer.mozilla.org/en-US/docs/Web/API/Window/crashReport) property.

When the browser crashes, the information stored in the key-value store is added to a `CrashReport` and sent to a reporting server. The reporting server endpoint and its mapping to a particular URL are set using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header.

- If a `crash-reporting` server endpoint is defined, crash reports are delivered there. For example:
  ```http
  Reporting-Endpoints: crash-reporting="https://example.com/reports"
  ```
- If a `crash-reporting` endpoint is not defined, but a [`default` reporting server endpoint](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) is defined, crash reports are delivered there. For example:
  ```http
  Reporting-Endpoints: default="https://example.com/reports"
  ```
- If neither endpoint is defined, crash reports are not delivered.

## Examples

### Sending a report to a reporting endpoint

Configuring a web page to send a crash report requires that you define a reporting server endpoint using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header, for example `https://example.com/reports`, as described earlier.

A typical report structure is as follows:

```json
{
  "age": 27,
  "type": "crash",
  "url": "https://example.com/",
  "user_agent": "Mozilla/5.0 (X11; Linux x86_64; rv:60.0) Gecko/20100101 Firefox/60.0",
  "body": {
    "sourceFile": "https://example.com/",
    "reason": "unresponsive",
    "stack": "SomeError: ... at ...",
    "is_top_level": true,
    "visibility_state": "visible",
    "crash_report_api": {
      "crash_data_1": "0001",
      "crash_data_2": "0002"
    }
  }
}
```

The report will be sent as a JSON object in a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request to the endpoint whenever the browser crashes.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CrashReport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CrashReport)

## See also

- [CrashReportContext](Web-API-CrashReportContext--c494f598bc.md)
- [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [Reporting API](Web-API-Reporting_API--f9fe17ef41.md)
