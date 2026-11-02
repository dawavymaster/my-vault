---
title: MDN — PerformanceEntry
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 46e6e4d7eb51eb0586132e3eaedbb7771dbc07f42d06896026578bc39652c8d0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
---

# MDN — PerformanceEntry

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) · [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) · [LayoutShift](Web-API-LayoutShift--923ea952f1.md) · [Performance: mark() method](Web-API-Performance-mark--6bdae5f863.md) · [Performance: measure() method](Web-API-Performance-measure--e52eee52b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceentry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceentry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceEntry`

## Reference text

*[worker availability: see upstream page]*

The **`PerformanceEntry`** object encapsulates a single performance metric that is part of the browser's performance timeline.

The Performance API offers built-in metrics which are specialized subclasses of `PerformanceEntry`. This includes entries for resource loading, event timing, and more.

A performance entry can also be created by calling the [Performance.mark()](Web-API-Performance-mark--6bdae5f863.md) or [Performance.measure()](Web-API-Performance-measure--e52eee52b7.md) methods at an explicit point in an application. This allows you to add your own metrics to the performance timeline.

The `PerformanceEntry` instances will always be one of the following subclasses:

- [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) *[experimental]*
- [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md)
- [LayoutShift](Web-API-LayoutShift--923ea952f1.md) *[experimental]*
- `PerformanceContainerTiming` *[experimental]*
- [PerformanceElementTiming](Web-API-PerformanceElementTiming--5bc5d899e2.md) *[experimental]*
- [PerformanceEventTiming](Web-API-PerformanceEventTiming--aaca32221b.md)
- [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md) *[experimental]*
- [PerformanceLongTaskTiming](Web-API-PerformanceLongTaskTiming--c414724ea8.md) *[experimental]*
- [PerformanceMark](Web-API-PerformanceMark--828fc97042.md)
- [PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md)
- [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md)
- [PerformancePaintTiming](Web-API-PerformancePaintTiming--6e97975a0e.md)
- [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md)
- [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) *[experimental]*
- [PerformanceSoftNavigation](Web-API-PerformanceSoftNavigation--5894b4f55d.md) *[experimental]*
- [TaskAttributionTiming](Web-API-TaskAttributionTiming--8642189c86.md) *[experimental]*
- [VisibilityStateEntry](Web-API-VisibilityStateEntry--b0c98b9bea.md)

## Instance properties

- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]*
  - : A string representing the name for a performance entry. The value depends on the subtype.
- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the duration of the performance entry.
- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]*
  - : A string representing the type of performance metric. For example, `"mark"` when [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) is used.
- [PerformanceEntry.navigationId](Web-API-PerformanceEntry-navigationId--e89b0f0c6c.md) *[read-only]* *[experimental]*
  - : The ID of the navigation the performance entry was emitted under.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the starting time for the performance metric.

## Instance methods

- [PerformanceEntry.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/toJSON)
  - : Returns a JSON-serializable plain object representing the `PerformanceEntry` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Examples

### Working with performance entries

The following example creates `PerformanceEntry` objects that are of the types [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) and [PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md).
The `PerformanceMark` and `PerformanceMeasure` subclasses inherit the `duration`, `entryType`, `name`, and `startTime` properties from `PerformanceEntry` and set them to their appropriate values.

```js
// Place at a location in the code that starts login
performance.mark("login-started");

// Place at a location in the code that finishes login
performance.mark("login-finished");

// Measure login duration
performance.measure("login-duration", "login-started", "login-finished");

function perfObserver(list, observer) {
  list.getEntries().forEach((entry) => {
    if (entry.entryType === "mark") {
      console.log(`${entry.name}'s startTime: ${entry.startTime}`);
    }
    if (entry.entryType === "measure") {
      console.log(`${entry.name}'s duration: ${entry.duration}`);
    }
  });
}
const observer = new PerformanceObserver(perfObserver);
observer.observe({ entryTypes: ["measure", "mark"] });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry)
