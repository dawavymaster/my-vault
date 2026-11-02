---
title: 'MDN — PerformanceObserver: PerformanceObserver() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/PerformanceObserver
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 51048fa4add06edc0de4e9af3430da9f78e351de44a61db5dce40feb8cbc9caa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 281
---

# MDN — PerformanceObserver: PerformanceObserver() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Performance](Web-API-Performance--756d1d4876.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) · [PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md) · [PerformanceObserver: observe() method](Web-API-PerformanceObserver-observe--df92b05195.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/PerformanceObserver) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceobserver/performanceobserver/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceobserver/performanceobserver/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.PerformanceObserver.PerformanceObserver`

## Reference text

*[worker availability: see upstream page]*

The **`PerformanceObserver()`** constructor creates a new [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) object with the given observer `callback`. The observer callback is invoked when [performance entry events](Web-API-PerformanceEntry--eb97e43d79.md) are recorded for the [entry types](Web-API-PerformanceEntry-entryType--775e676772.md) that have been registered, via the [observe()](Web-API-PerformanceObserver-observe--df92b05195.md) method.

## Syntax

```js-nolint
new PerformanceObserver(callback)
```

### Parameters

- `callback`
  - : A `PerformanceObserverCallback` callback that will be invoked when observed performance events are recorded. When the callback is invoked, the following parameters are available:
    - `entries`
      - : The [list of performance observer entries](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserverEntryList).
    - `observer`
      - : The [observer](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) object that is receiving the above entries.
    - `options`
      - : An object with the following properties:
        - `droppedEntriesCount`
          - : The number of entries which could not be recorded because the [Performance](Web-API-Performance--756d1d4876.md) object's internal buffer was full.

            Note that this is only provided the first time the observer calls the callback, when the buffered entries are replayed. Once the observer starts making future observations, it no longer needs to use the buffer. After the first time, `options` will be an empty object (`{}`).

### Return value

A new [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) object which will call the specified `callback` when observed performance events occur.

## Examples

### Creating a PerformanceObserver

The following example creates a `PerformanceObserver` watching for "mark" ([PerformanceMark](Web-API-PerformanceMark--828fc97042.md)) and "measure" ([PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md)) events.
The `perfObserver` callback provides a `list` ([PerformanceObserverEntryList](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserverEntryList)) which allows you get observed performance entries.

```js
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

### Dropped buffer entries

You can use [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) with a `buffered` flag to listen to past performance entries.
There is a buffer size limit, though. The performance observer callback contains an `options` object: the first time the observer calls the callback, the `options` parameter will have a `droppedEntriesCount` property that tells you how many entries were dropped due to the buffer storage being full. Subsequent callbacks will have an empty `options` parameter.

```js
function perfObserver(list, observer, options) {
  list.getEntries().forEach((entry) => {
    // do something with the entries
  });
  if (options?.droppedEntriesCount > 0) {
    console.warn(
      `${options?.droppedEntriesCount} entries got dropped due to the buffer being full.`,
    );
  }
}

const observer = new PerformanceObserver(perfObserver);
observer.observe({ type: "resource", buffered: true });
```

Usually, there are a lot of resource timing entries, and for these entries specifically, you can also set a larger buffer using [performance.setResourceTimingBufferSize()](https://developer.mozilla.org/en-US/docs/Web/API/performance/setResourceTimingBufferSize) and watch for the [resourcetimingbufferfull](https://developer.mozilla.org/en-US/docs/Web/API/Performance/resourcetimingbufferfull_event) event.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/PerformanceObserver)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/PerformanceObserver)
