---
title: 'MDN — PerformanceResourceTiming: workerStart property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/workerStart
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 18c1a0cdad73d1b7f3bc1f9d426cc86eaefb2a86b8ea7ac78f92aadf27da64ba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 213
---

# MDN — PerformanceResourceTiming: workerStart property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [FetchEvent](Web-API-FetchEvent--91be10df86.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) · [PerformanceResourceTiming: fetchStart property](Web-API-PerformanceResourceTiming-fetchStart--dc1d217c33.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/workerStart) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/workerstart/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/workerstart/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceResourceTiming.workerStart`

## Reference text

*[worker availability: see upstream page]*

The **`workerStart`** read-only property of the [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) interface returns a
[DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately before dispatching the [FetchEvent](Web-API-FetchEvent--91be10df86.md) if a Service Worker thread is already running, or immediately before starting the Service Worker thread if it is not already running. If the resource is not intercepted by a Service Worker the property will always return 0.

## Value

The `workerStart` property can have the following values:

- A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md).
- `0` if no service worker is used.
- `0` if the resource is a cross-origin request and no [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) HTTP response header is used.

## Examples

### Measuring ServiceWorker processing time

The `workerStart` and [fetchStart](Web-API-PerformanceResourceTiming-fetchStart--dc1d217c33.md) properties can be used to measure the processing time of a [ServiceWorker](Web-API-ServiceWorker--f41532192a.md).

```js
const workerProcessingTime = entry.fetchStart - entry.workerStart;
```

Example using a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), which notifies of new `resource` performance entries as they are recorded in the browser's performance timeline. Use the `buffered` option to access entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    const workerProcessingTime = entry.fetchStart - entry.workerStart;
    if (workerProcessingTime > 0) {
      console.log(
        `${entry.name}: Worker processing time: ${workerProcessingTime}ms`,
      );
    }
  });
});

observer.observe({ type: "resource", buffered: true });
```

Example using [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md), which only shows `resource` performance entries present in the browser's performance timeline at the time you call this method:

```js
const resources = performance.getEntriesByType("resource");
resources.forEach((entry) => {
  const workerProcessingTime = entry.fetchStart - entry.workerStart;
  if (workerProcessingTime > 0) {
    console.log(
      `${entry.name}: Worker processing time: ${workerProcessingTime}ms`,
    );
  }
});
```

### Cross-origin timing information

If the value of the `workerStart` property is `0`, the resource might be a cross-origin request. To allow seeing cross-origin timing information, the [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) HTTP response header needs to be set.

For example, to allow `https://developer.mozilla.org` to see timing resources, the cross-origin resource should send:

```http
Timing-Allow-Origin: https://developer.mozilla.org
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/workerStart)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/workerStart)

## See also

- [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin)
