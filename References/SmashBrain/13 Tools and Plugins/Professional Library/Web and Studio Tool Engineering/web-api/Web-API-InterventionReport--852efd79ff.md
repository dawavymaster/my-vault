---
title: MDN — InterventionReport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/InterventionReport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 133aeda092e6dd7d896e0ec94a259a6accc88d8c7bfa05c1868fd55ba3c7f3b7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 664
upstream_status:
- experimental
---

# MDN — InterventionReport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) · [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) · [Reporting-Endpoints header](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/InterventionReport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/interventionreport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/interventionreport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReportingObserver.ReportingObserver.options_parameter.types_property.intervention`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/InterventionReport)

The `InterventionReport` dictionary of the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) represents an intervention report.

An intervention report may be generated when usage of a feature in a web document has been blocked by the browser for reasons such as security, performance, or user annoyance.
Reports of this type can be observed from within a page using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md), and a serialized version can be sent to a [reporting server endpoint](Web-API-Reporting_API--f9fe17ef41.md).

## Instance properties

- `body`
  - : The body of the report.
    This is an object with the following properties:
    - `columnNumber` *[experimental]*
      - : A string representing the character position in the source file line in which the intervention occurred, if known, or `null` otherwise.

    - `id` *[experimental]*
      - : A string representing the intervention that generated the report.
        This can be used to group reports.

    - `lineNumber` *[experimental]*
      - : A string representing the line in the source file where the intervention occurred, if known, or `null` otherwise.

    - `message` *[experimental]*
      - : A string containing a human-readable description of the intervention, including information such how the intervention could be avoided.
        This typically matches the message a browser will display in its DevTools console when an intervention is imposed, if one is available.

    - `sourceFile` *[experimental]*
      - : A string containing the path to the source file which first used the indicated API (and which caused the intervention), if known, or `null` otherwise.

- `type`
  - : The string `"intervention"` indicating that this is an intervention report.

- `url`
  - : A string representing the URL of the document that generated the report.

## Description

An intervention report may be generated when usage of a feature in a web document has been blocked by the browser for reasons such as security, performance, or user annoyance.
For example, an advertisement can trigger a [Heavy Ad Intervention](https://developer.chrome.com/docs/web-platform/heavy-ads-intervention) (developer.chrome.com) if it slows page responsiveness or otherwise affects the user experience.

You can monitor for intervention reports within the page in which they are triggered using the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md).
To do this you create a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object to listen for reports, passing a callback method and an (optional) options property specifying the types of reports that you want to report on.
The callback method is then called with reports of the requested types, passing a report object.
For intervention reports, the object will be an `InterventionReport` instance (which has the [`type`](#type) property set to `"intervention"`).

A typical intervention report is shown below (copied from the specification).
Note that `url` represents the original page that was loaded, while `body.sourceFile`, `body.lineNumber` and `body.columnNumber` indicate the specific location of the API call that triggered the intervention.

```json
{
  "type": "intervention",
  "url": "https://example.com/",
  "body": {
    "id": "audio-no-gesture",
    "message": "A request to play audio was blocked because it was not triggered by user activation (such as a click).",
    "sourceFile": "https://example.com/index.js",
    "lineNumber": 1234,
    "columnNumber": 42
  }
}
```

Intervention reports are also sent as a JSON object in a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request to the [reporting server endpoint](Web-API-Reporting_API--f9fe17ef41.md) named `"default"`, if it is defined.
The reporting server endpoint and its mapping to a particular URL are set using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header.

The structure of the server report is almost exactly the same as `InterventionReport`, except that it additionally includes `age` and `user_agent` fields.

```json
{
  "type": "intervention",
  "age": 27,
  "url": "https://example.com/",
  "user_agent": "Mozilla/5.0 (X11; Linux x86_64; rv:60.0) Gecko/20100101 Firefox/60.0",
  "body": {
    "id": "audio-no-gesture",
    "message": "A request to play audio was blocked because it was not triggered by user activation (such as a click).",
    "sourceFile": "https://example.com/index.js",
    "lineNumber": 1234,
    "columnNumber": 42
  }
}
```

## Examples

### Using the `ReportingObserver` interface

To observe intervention reports within the page, we construct a new [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object to listen for reports with the type `"intervention"`, passing a callback that will receive and log the reports.
This code needs to be loaded before the script that causes the violation:

```js
const options = {
  types: ["intervention"],
  buffered: true,
};

const observer = new ReportingObserver((reports, observer) => {
  reports.forEach((report) => {
    console.log(report);
    console.log(JSON.stringify(report));
  });
}, options);

// Start the observer
observer.observe();
```

The stringified version of the report might look similar to the object below.
Note that the `type` is `"intervention"`.

```json
{
  "type": "intervention",
  "url": "https://example.com/",
  "body": {
    "id": "audio-no-gesture",
    "message": "A request to play audio was blocked because it was not triggered by user activation (such as a click).",
    "sourceFile": "https://example.com/index.js",
    "lineNumber": 1234,
    "columnNumber": 42
  }
}
```

### Sending a report to a reporting endpoint

Configuring a web page to send an intervention report requires that you set a [reporting server endpoint](Web-API-Reporting_API--f9fe17ef41.md) named "default" using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header.
Below we set the `default` endpoint to `https://example.com/intervention`:

The report will then be sent as a JSON object in a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request to the endpoint whenever an intervention occurs.
It has the same structure as `InterventionReport`, except for the addition of `age` and `user_agent` properties.

```json
[
  {
    "type": "intervention",
    "age": 27,
    "url": "https://example.com/",
    "user_agent": "Mozilla/5.0 (X11; Linux x86_64; rv:60.0) Gecko/20100101 Firefox/60.0",
    "body": {
      "id": "audio-no-gesture",
      "message": "A request to play audio was blocked because it was not triggered by user activation (such as a click).",
      "sourceFile": "https://example.com/index.js",
      "lineNumber": 1234,
      "columnNumber": 42
    }
  }
]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InterventionReport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InterventionReport)

## See also

- [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md)
- [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [Reporting API](Web-API-Reporting_API--f9fe17ef41.md)
- [The Reporting API](https://developer.chrome.com/docs/capabilities/web-apis/reporting-api) (developer.chrome.com)
