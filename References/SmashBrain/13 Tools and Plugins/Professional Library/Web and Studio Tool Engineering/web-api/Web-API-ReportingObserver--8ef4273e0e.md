---
title: MDN — ReportingObserver
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 26dc42d81c3e0be358e865fe15978ad41be1fabbac1a283d7330f6c3fc3a5c85
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 201
---

# MDN — ReportingObserver

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReportingObserver: ReportingObserver() constructor](Web-API-ReportingObserver-ReportingObserver--c829a12962.md) · [Reporting API](Web-API-Reporting_API--f9fe17ef41.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/reportingobserver/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/reportingobserver/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReportingObserver`

## Reference text

*[worker availability: see upstream page]*

The `ReportingObserver` interface of the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) allows you to collect and access reports.

## Constructor

- [ReportingObserver()](Web-API-ReportingObserver-ReportingObserver--c829a12962.md)
  - : Creates a new `ReportingObserver` object instance, which can be used to collect and access reports.

## Instance properties

_This interface has no properties defined on it._

## Instance methods

- [ReportingObserver.disconnect()](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver/disconnect)
  - : Stops a reporting observer that had previously started observing from collecting reports.
- [ReportingObserver.observe()](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver/observe)
  - : Instructs a reporting observer to start collecting reports in its report queue.
- [ReportingObserver.takeRecords()](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver/takeRecords)
  - : Returns the current list of reports contained in the observer's report queue, and empties the queue.

## Events

_This interface has no events that fire on it._

## Examples

### Displaying deprecation reports

This example shows how to observe `"deprecation"` reports using a `ReportingObserver`.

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

First we construct a new `ReportingObserver` object to listen for reports with the type `"deprecation"`, passing a callback that will receive and log the reports.

```js
const options = {
  types: ["deprecation"],
  buffered: true,
};

const observer = new ReportingObserver((reports, observer) => {
  reports.forEach((report) => {
    // console.log(report);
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReportingObserver)

## See also

- [Reporting API](Web-API-Reporting_API--f9fe17ef41.md)
