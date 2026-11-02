---
title: 'MDN — PerformanceNavigationTiming: loadEventStart property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/loadEventStart
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 16ba30673e8900318197b844fd4eafff5e99469ae1f99de50f0b0775edfe8acb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
---

# MDN — PerformanceNavigationTiming: loadEventStart property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [Window: load event](Web-API-Window-load_event--2e859ee927.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/loadEventStart) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancenavigationtiming/loadeventstart/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancenavigationtiming/loadeventstart/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceNavigationTiming.loadEventStart`

## Reference text

The **`loadEventStart`** read-only property returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately before the current document's [`load`](Web-API-Window-load_event--2e859ee927.md) event handler starts.

## Value

A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately before the current document's [`load`](Web-API-Window-load_event--2e859ee927.md) event handler starts.

## Examples

### Measuring `load` event handler time

The `loadEventStart` property can be used to measure how long it takes to process the [`load`](Web-API-Window-load_event--2e859ee927.md) event handler.

This is useful to measure the time of long-running [`load`](Web-API-Window-load_event--2e859ee927.md) event handlers.

```js
window.addEventListener("load", (event) => {
  // Some long running code
});
```

Example using a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), which notifies of new `navigation` performance entries as they are recorded in the browser's performance timeline. Use the `buffered` option to access entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    const loadEventTime = entry.loadEventEnd - entry.loadEventStart;
    if (loadEventTime > 0) {
      console.log(`${entry.name}: load event handler time: ${loadEventTime}ms`);
    }
  });
});

observer.observe({ type: "navigation", buffered: true });
```

Example using [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md), which only shows `navigation` performance entries present in the browser's performance timeline at the time you call this method:

```js
const entries = performance.getEntriesByType("navigation");
entries.forEach((entry) => {
  const loadEventTime = entry.loadEventEnd - entry.loadEventStart;
  if (loadEventTime > 0) {
    console.log(`${entry.name}:
      load event handler time: ${loadEventTime}ms`);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/loadEventStart)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/loadEventStart)

## See also

- [`load`](Web-API-Window-load_event--2e859ee927.md) event
