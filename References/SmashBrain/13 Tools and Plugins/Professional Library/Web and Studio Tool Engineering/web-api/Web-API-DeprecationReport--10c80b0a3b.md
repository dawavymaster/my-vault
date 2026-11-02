---
title: MDN — DeprecationReport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DeprecationReport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1faac5eb69b16f4d063e3e279f7bdc0975c22c66efffdb9d6e8fd55cc072574d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 741
---

# MDN — DeprecationReport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) · [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) · [Reporting-Endpoints header](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) · [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DeprecationReport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/deprecationreport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/deprecationreport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReportingObserver.ReportingObserver.options_parameter.types_property.deprecation`

## Reference text

The `DeprecationReport` dictionary of the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) represents a deprecation report.

A deprecation report may be generated when a deprecated feature (for example a deprecated API method) is used on a document.
Note that receiving useful deprecation reports relies on browser vendors adding these warnings for deprecated features.

Reports of this type can be observed from within a page using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md), and a serialized version can be sent to the default [reporting server endpoint](Web-API-Reporting_API--f9fe17ef41.md).

## Instance properties

- `body`
  - : The body of the report.
    This is an object with the following properties:
    - `id` *[experimental]*
      - : A string representing the feature or API that is deprecated, for example `NavigatorGetUserMedia`.
        This can be used to group reports by deprecated feature.
    - `anticipatedRemoval` *[experimental]*
      - : A [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object (rendered as a string) representing the date when the feature is expected to be removed from the current browser.
        If the date is not known, this property will return `null`.
        This value can be used to prioritize warnings.
        If this property returns `null` because the date is unknown, then the deprecation should be considered low priority.
    - `message` *[experimental]*
      - : A string containing a human-readable description of the deprecation, including information such as what newer feature has superseded it, if any.
        This typically matches the message a browser will display in its DevTools console when a deprecated feature is used, if one is available.
    - `sourceFile` *[experimental]*
      - : A string containing the path to the source file where the deprecated feature was used, if known, or `null` otherwise.
    - `lineNumber` *[experimental]*
      - : A number representing the line in the source file in which the deprecated feature was used, if known, or `null` otherwise.
    - `columnNumber` *[experimental]*
      - : A number representing the character position in the line of the source file in which the deprecated feature was first used, if known, or `null` otherwise.

- `type`
  - : The string `"deprecation"` indicating that this is a deprecation report.
- `url`
  - : A string representing the URL of the document that generated the report.

## Description

A deprecation report may be generated when a deprecated feature (for example a deprecated API method) is used on a document.

You can monitor for deprecation reports within the page in which they are triggered using the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md).
To do this you create a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) object to listen for reports, passing a callback method, and optionally an `options` property specifying the types of reports that you want to report on.
The callback method is then called with reports of the requested types, passing a report object.
For deprecation reports, the object will be a `DeprecationReport` instance (which has the [`type`](#type) property set to `"deprecation"`).

A typical deprecation report is shown below.
Note that `url` represents the original page that was loaded, while `body.sourceFile`, `body.lineNumber` and `body.columnNumber` indicate the specific location of the API call that triggered the intervention (in this example they are the same file).

```json
{
  "type": "deprecation",
  "url": "https://example.com/",
  "body": {
    "sourceFile": "https://example.com/",
    "lineNumber": 54,
    "columnNumber": 11,
    "id": "XMLHttpRequestSynchronousInNonWorkerOutsideBeforeUnload",
    "message": "Synchronous `XMLHttpRequest` on the main thread is deprecated because of its detrimental effects to the end user's experience. For more help, check https://xhr.spec.whatwg.org/.",
    "anticipatedRemoval": null
  }
}
```

Deprecation reports are also sent as a JSON object in a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request to the [reporting server endpoint](Web-API-Reporting_API--f9fe17ef41.md) named `"default"`, if it is defined.
The reporting server endpoint and its mapping to a particular URL are set using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header.

The structure of the server report is almost exactly the same as `DeprecationReport`, except that it additionally includes `age` and `user_agent` fields.

```json
{
  "type": "deprecation",
  "age": 27,
  "url": "https://example.com/",
  "user_agent": "Mozilla/5.0 (X11; Linux x86_64; rv:60.0) Gecko/20100101 Firefox/60.0",
  "body": {
    "sourceFile": "https://example.com/",
    "lineNumber": 54,
    "columnNumber": 11,
    "id": "XMLHttpRequestSynchronousInNonWorkerOutsideBeforeUnload",
    "message": "Synchronous `XMLHttpRequest` on the main thread is deprecated because of its detrimental effects to the end user's experience. For more help, check https://xhr.spec.whatwg.org/.",
    "anticipatedRemoval": null
  }
}
```

## Examples

### Using the `ReportingObserver` interface

This example shows how to observe `"deprecation"` reports within a page that triggers them.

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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeprecationReport)

### Sending a report to a reporting endpoint

Configuring a web page to send a deprecation report requires that you set a [reporting server endpoint](Web-API-Reporting_API--f9fe17ef41.md) named "default" using the [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) header.
Below we set the `default` endpoint to `https://example.com/deprecation`:

The report will then be sent as a JSON object in a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request to the endpoint whenever a deprecated API is used.
It has the same structure as `DeprecationReport`, except for the addition of `age` and `user_agent` properties.

```json
[
  {
    "type": "deprecation",
    "age": 27,
    "url": "https://example.com/",
    "user_agent": "Mozilla/5.0 (X11; Linux x86_64; rv:60.0) Gecko/20100101 Firefox/60.0",
    "body": {
      "sourceFile": "https://example.com/",
      "lineNumber": 54,
      "columnNumber": 11,
      "id": "XMLHttpRequestSynchronousInNonWorkerOutsideBeforeUnload",
      "message": "Synchronous `XMLHttpRequest` on the main thread is deprecated because of its detrimental effects to the end user's experience. For more help, check https://xhr.spec.whatwg.org/.",
      "anticipatedRemoval": null
    }
  }
]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeprecationReport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeprecationReport)

## See also

- [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md)
- [Reporting-Endpoints](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [Reporting API](Web-API-Reporting_API--f9fe17ef41.md)
- [The Reporting API](https://developer.chrome.com/docs/capabilities/web-apis/reporting-api) (developer.chrome.com)
