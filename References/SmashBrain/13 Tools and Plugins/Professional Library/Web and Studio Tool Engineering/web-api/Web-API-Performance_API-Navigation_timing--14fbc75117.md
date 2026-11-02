---
title: MDN — Navigation timing
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Navigation_timing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 294a8f43b5c52a235b71a81a418ab5303577c1d70ef4d8af49e628f2c8bb1257
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 519
---

# MDN — Navigation timing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: DOMContentLoaded event](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: startTime property](Web-API-PerformanceEntry-startTime--6d350bb58f.md) · [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) · [PerformanceNavigationTiming: confidence property](Web-API-PerformanceNavigationTiming-confidence--2590d889e4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Navigation_timing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance_api/navigation_timing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance_api/navigation_timing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`

## Reference text

[MDN DefaultAPISidebar — Performance API](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Navigation_timing)

Navigation Timing is part of the Performance API and provides metrics associated with navigating from one page to another. For example, you can determine how much time it takes to load or unload a document, or log the time it took until [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) construction has finished and interaction with the DOM is possible.

Only the current document is included, so usually there is only one [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) object to observe. It extends the [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) interface with the [entryType](Web-API-PerformanceEntry-entryType--775e676772.md) of `"navigation"` and also inherits from [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md), so all of the timestamps from the process of fetching the document are available as well.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Navigation_timing)

## Navigation timestamps

[Source image: Timestamp diagram listing timestamps in the order in which they are recorded for the fetching of a document](https://mdn.github.io/shared-assets/images/diagrams/api/performance/timestamp-diagram.svg)
Figure 1. Navigation timestamps ([source](https://w3c.github.io/navigation-timing/#process)).

The document navigation timestamps (in addition to those from [Resource Timing](Web-API-Performance_API-Resource_timing--1b80352855.md)) are:

1. [startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md): Always 0.
2. [unloadEventStart](Web-API-PerformanceNavigationTiming-unloadEventStart--2e3d48c9fe.md): (if there is a previous document) the timestamp immediately before the current document's [`unload`](Web-API-Window-unload_event--c3a1465529.md) event handler starts.
3. [unloadEventEnd](Web-API-PerformanceNavigationTiming-unloadEventEnd--f3bd2ba778.md): (if there is a previous document) the timestamp immediately after the current document's [`unload`](Web-API-Window-unload_event--c3a1465529.md) event handler completes.
4. [domInteractive](Web-API-PerformanceNavigationTiming-domInteractive--1d6f7bc8b9.md): timestamp when DOM construction is finished and interaction with it from JavaScript is possible.
5. [domContentLoadedEventStart](Web-API-PerformanceNavigationTiming-domContentLoadedEventStart--16a8c42369.md): timestamp immediately before the current document's [`DOMContentLoaded`](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event handler starts.
6. [domContentLoadedEventEnd](Web-API-PerformanceNavigationTiming-domContentLoadedEventEnd--49f3dedab5.md): timestamp immediately after the current document's [`DOMContentLoaded`](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event handler completes.
7. [domComplete](Web-API-PerformanceNavigationTiming-domComplete--ac54f75f2c.md): timestamp when the document and all sub-resources have finished loading.
8. [loadEventStart](Web-API-PerformanceNavigationTiming-loadEventStart--da3afe9a7b.md): timestamp immediately before the current document's [`load`](Web-API-Window-load_event--2e859ee927.md) event handler starts.
9. [loadEventEnd](Web-API-PerformanceNavigationTiming-loadEventEnd--759665bc0d.md): timestamp immediately after the current document's [`load`](Web-API-Window-load_event--2e859ee927.md) event handler completes.

## Performance timing confidence

The [PerformanceNavigationTiming.confidence](Web-API-PerformanceNavigationTiming-confidence--2590d889e4.md) property returns a [PerformanceTimingConfidence](Web-API-PerformanceTimingConfidence--c825f31591.md) object containing information that indicates whether a performance record reflects typical application performance, or is likely affected by external factors.

For example, if a website has loaded after a browser "cold start" or session restore, its pages may load more slowly as a result. In such cases, a `low` confidence [value](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/value) would be returned for an associated performance record. On the other hand, if the browser determines a returned performance record to be representative of typical application performance, a `high` confidence value is returned.

This confidence measure is useful for developers when trying to determine whether a performance issue is a legitimate concern, or an outlier being caused by external factors. See [PerformanceTimingConfidence](Web-API-PerformanceTimingConfidence--c825f31591.md) for more information.

## Other properties

The [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) interface provides additional properties such as [redirectCount](Web-API-PerformanceNavigationTiming-redirectCount--63fd439477.md) returning the number of redirects and [type](Web-API-PerformanceNavigationTiming-type--6092399bad.md) indicating the type of navigation.

## Example

The `domContentLoadedEventEnd` and `domContentLoadedEventStart` timestamps can be used to measure how long it takes to process the [`DOMContentLoaded`](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event handler.

This example uses a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), which notifies the caller about new `navigation` performance entries as they are recorded in the browser's performance timeline. The example uses the `buffered` option to access entries that were recorded before the observer was created.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    const domContentLoadedTime =
      entry.domContentLoadedEventEnd - entry.domContentLoadedEventStart;
    console.log(
      `${entry.name}: DOMContentLoaded processing time: ${domContentLoadedTime}ms`,
    );
  });
});

observer.observe({ type: "navigation", buffered: true });
```

For more examples, see the property pages in the [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) reference documentation.

## See also

- [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md)
- [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md)
