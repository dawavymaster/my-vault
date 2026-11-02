---
title: 'MDN — PerformanceNavigationTiming: domContentLoadedEventStart property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/domContentLoadedEventStart
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9846a4b7bb342e16a7b7403380abfb5845499f5ad352aa1adbb90eb22b8d436f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — PerformanceNavigationTiming: domContentLoadedEventStart property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Document: DOMContentLoaded event](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceNavigationTiming: domContentLoadedEventEnd property](Web-API-PerformanceNavigationTiming-domContentLoadedEventEnd--49f3dedab5.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/domContentLoadedEventStart) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancenavigationtiming/domcontentloadedeventstart/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancenavigationtiming/domcontentloadedeventstart/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceNavigationTiming.domContentLoadedEventStart`

## Reference text

The **`domContentLoadedEventStart`** read-only property returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately before the current document's [`DOMContentLoaded`](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event handler starts.

Typically frameworks and libraries wait for the `DOMContentLoaded` event before starting to run their code. We can use the `domContentLoadedEventStart` and the [`domContentLoadedEventEnd`](Web-API-PerformanceNavigationTiming-domContentLoadedEventEnd--49f3dedab5.md) properties to calculate how long this takes to run.

## Value

A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately before the current document's [`DOMContentLoaded`](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event handler starts.

## Examples

### Measuring `DOMContentLoaded` event handler time

The `domContentLoadedEventStart` property can be used to measure how long it takes process the [`DOMContentLoaded`](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event handler.

Example using a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), which notifies of new `navigation` performance entries as they are recorded in the browser's performance timeline. Use the `buffered` option to access entries from before the observer creation.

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

Example using [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md), which only shows `navigation` performance entries present in the browser's performance timeline at the time you call this method:

```js
const entries = performance.getEntriesByType("navigation");
entries.forEach((entry) => {
  const domContentLoadedTime =
    entry.domContentLoadedEventEnd - entry.domContentLoadedEventStart;
  console.log(
    `${entry.name}: DOMContentLoaded processing time: ${domContentLoadedTime}ms`,
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/domContentLoadedEventStart)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/domContentLoadedEventStart)

## See also

- [DOMContentLoaded](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md)
