---
title: MDN — PerformanceNavigationTiming
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e9a3d6110255f67d0fca393ead5a6be8ba1fb98dc00c0f90c9cba486ac31bbfb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 485
---

# MDN — PerformanceNavigationTiming

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Document: DOMContentLoaded event](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) · [NotRestoredReasons](Web-API-NotRestoredReasons--018fb8afcf.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancenavigationtiming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancenavigationtiming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceNavigationTiming`

## Reference text

The **`PerformanceNavigationTiming`** interface provides methods and properties to store and retrieve metrics regarding the browser's document navigation events. For example, this interface can be used to determine how much time it takes to load or unload a document.

Only the current document is included in the performance timeline, so there is only one `PerformanceNavigationTiming` object in the performance timeline. It inherits all of the properties and methods of [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) and [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming)

The following diagram shows all of the timestamp properties defined in `PerformanceNavigationTiming`.

[Source image: Timestamp diagram listing timestamps in the order in which they are recorded for the fetching of a document](https://mdn.github.io/shared-assets/images/diagrams/api/performance/timestamp-diagram.svg)

## Instance properties

This interface extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties by qualifying and constraining them as follows:

- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]*
  - : Returns `"navigation"`.
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]*
  - : Returns the [document's URL](https://developer.mozilla.org/en-US/docs/Web/API/Document/URL).
    Note that [text fragments](../web-uri/Web-URI-Reference-Fragment-Text_fragments--ca49874335.md), and any other fragment directives, are stripped from the URL.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) with a value of `0`.
- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]*
  - : Returns a [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) that is the difference between the [PerformanceNavigationTiming.loadEventEnd](Web-API-PerformanceNavigationTiming-loadEventEnd--759665bc0d.md) and [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) properties.

This interface also extends the following [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) properties by qualifying and constraining them as follows:

- [PerformanceResourceTiming.initiatorType](Web-API-PerformanceResourceTiming-initiatorType--5736a040e7.md) *[read-only]*
  - : Returns `"navigation"`.

The interface also supports the following properties:

- [PerformanceNavigationTiming.activationStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/activationStart) *[read-only]* *[experimental]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time between when a document starts prerendering and when it is activated.
- [PerformanceNavigationTiming.confidence](Web-API-PerformanceNavigationTiming-confidence--2590d889e4.md) *[read-only]* *[experimental]*
  - : A [PerformanceTimingConfidence](Web-API-PerformanceTimingConfidence--c825f31591.md) object containing information that indicates whether a performance record reflects typical application performance, or is likely affected by external factors.
- [PerformanceNavigationTiming.criticalCHRestart](Web-API-PerformanceNavigationTiming-criticalCHRestart--9b6bf0daec.md) *[read-only]* *[experimental]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time at which the connection restart occurred due to [Critical-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Critical-CH) HTTP response header mismatch.
- [PerformanceNavigationTiming.domComplete](Web-API-PerformanceNavigationTiming-domComplete--ac54f75f2c.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately before the user agent sets the document's [`readyState`](https://developer.mozilla.org/en-US/docs/Web/API/Document/readyState) to `"complete"`.
- [PerformanceNavigationTiming.domContentLoadedEventEnd](Web-API-PerformanceNavigationTiming-domContentLoadedEventEnd--49f3dedab5.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately after the current document's [`DOMContentLoaded`](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event handler completes.
- [PerformanceNavigationTiming.domContentLoadedEventStart](Web-API-PerformanceNavigationTiming-domContentLoadedEventStart--16a8c42369.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately before the current document's [`DOMContentLoaded`](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event handler starts.
- [PerformanceNavigationTiming.domInteractive](Web-API-PerformanceNavigationTiming-domInteractive--1d6f7bc8b9.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately before the user agent sets the document's [`readyState`](https://developer.mozilla.org/en-US/docs/Web/API/Document/readyState) to `"interactive"`.
- [PerformanceNavigationTiming.loadEventEnd](Web-API-PerformanceNavigationTiming-loadEventEnd--759665bc0d.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately after the current document's [`load`](Web-API-Window-load_event--2e859ee927.md) event handler completes.
- [PerformanceNavigationTiming.loadEventStart](Web-API-PerformanceNavigationTiming-loadEventStart--da3afe9a7b.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately before the current document's [`load`](Web-API-Window-load_event--2e859ee927.md) event handler starts.
- [PerformanceNavigationTiming.notRestoredReasons](Web-API-PerformanceNavigationTiming-notRestoredReasons--5aab0fb961.md) *[read-only]* *[experimental]*
  - : A [NotRestoredReasons](Web-API-NotRestoredReasons--018fb8afcf.md) object providing report data on reasons why the current document was blocked from using the back/forward cache ([bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md)) on navigation.
- [PerformanceNavigationTiming.redirectCount](Web-API-PerformanceNavigationTiming-redirectCount--63fd439477.md) *[read-only]*
  - : A number representing the number of redirects since the last non-redirect navigation in the current browsing context.
- [PerformanceNavigationTiming.type](Web-API-PerformanceNavigationTiming-type--6092399bad.md) *[read-only]*
  - : A string representing the navigation type. Either `"navigate"`, `"reload"`, or `"back_forward"`.
- [PerformanceNavigationTiming.unloadEventEnd](Web-API-PerformanceNavigationTiming-unloadEventEnd--f3bd2ba778.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately after the current document's [`unload`](Web-API-Window-unload_event--c3a1465529.md) event handler completes.
- [PerformanceNavigationTiming.unloadEventStart](Web-API-PerformanceNavigationTiming-unloadEventStart--2e3d48c9fe.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately before the current document's [`unload`](Web-API-Window-unload_event--c3a1465529.md) event handler starts.

## Instance methods

- [PerformanceNavigationTiming.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/toJSON)
  - : Returns a JSON-serializable plain object representing the `PerformanceNavigationTiming` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming)

## See also

- [Performance.navigation](https://developer.mozilla.org/en-US/docs/Web/API/Performance/navigation)
- [PerformanceNavigation](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigation)
