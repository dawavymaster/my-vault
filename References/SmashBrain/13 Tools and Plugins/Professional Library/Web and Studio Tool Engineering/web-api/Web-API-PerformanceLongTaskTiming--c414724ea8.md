---
title: MDN — PerformanceLongTaskTiming
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongTaskTiming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 94e1fc7d776502f009ac7bb569132596cc414a0806e716aa95642b858b58fdf4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 373
upstream_status:
- experimental
---

# MDN — PerformanceLongTaskTiming

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: name property](Web-API-PerformanceEntry-name--186f495e5e.md) · [PerformanceEntry: startTime property](Web-API-PerformanceEntry-startTime--6d350bb58f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongTaskTiming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancelongtasktiming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancelongtasktiming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceLongTaskTiming`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongTaskTiming)

The **`PerformanceLongTaskTiming`** interface provides information about tasks that occupy the UI thread for 50 milliseconds or more.

`PerformanceLongTaskTiming` inherits from [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongTaskTiming)

## Instance properties

This interface extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties for long task timing performance entry types by qualifying them as follows:

- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the elapsed time between the start and end of the task, with a 1ms granularity.
- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]* *[experimental]*
  - : Always returns `"longtask"`
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]* *[experimental]*
  - : Returns one of the following strings referring to the browsing context or frame that can be attributed to the long task:
    - `"cross-origin-ancestor"`
    - `"cross-origin-descendant"`
    - `"cross-origin-unreachable"`
    - `"multiple-contexts"`
    - `"same-origin-ancestor"`
    - `"same-origin-descendant"`
    - `"same-origin"`
    - `"self"`
    - `"unknown"`
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time when the task started.

This interface also supports the following properties:

- [PerformanceLongTaskTiming.attribution](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongTaskTiming/attribution) *[read-only]* *[experimental]*
  - : Returns a sequence of [TaskAttributionTiming](Web-API-TaskAttributionTiming--8642189c86.md) instances.

## Instance methods

- [PerformanceLongTaskTiming.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongTaskTiming/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `PerformanceLongTaskTiming` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Description

Long tasks that block the main thread for 50ms or more cause, among other issues:

- Delayed [Time to interactive](https://developer.mozilla.org/en-US/docs/Glossary/Time%20to%20interactive) (TTI).
- High/variable input latency.
- High/variable event handling latency.
- Janky animations and scrolling.

A long task is any uninterrupted period where the main UI thread is busy for 50ms or longer. Common examples include:

- Long-running event handlers.
- Expensive reflows and other re-renders.
- Work the browser does between different turns of the event loop that exceeds 50 ms.

Long tasks refer to "culprit browsing context container", or "the container" for short, which is the top-level page, [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) or [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) that the task occurred within.

For tasks that don't occur within the top-level page and for figuring out which container is responsible for the long task, the [TaskAttributionTiming](Web-API-TaskAttributionTiming--8642189c86.md) interface provides the `containerId`, `containerName` and `containerSrc` properties, which may provide more information about the source of the task.

## Examples

### Getting long tasks

To get long task timing information, create a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) instance and then call its [`observe()`](Web-API-PerformanceObserver-observe--df92b05195.md) method, passing in `"longtask"` as the value of the [`type`](Web-API-PerformanceEntry-entryType--775e676772.md) option. You also need to set `buffered` to `true` to get access to long tasks the user agent buffered while constructing the document. The `PerformanceObserver` object's callback will then be called with a list of `PerformanceLongTaskTiming` objects which you can analyze.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    console.log(entry);
  });
});

observer.observe({ type: "longtask", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongTaskTiming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongTaskTiming)

## See also

- [TaskAttributionTiming](Web-API-TaskAttributionTiming--8642189c86.md)
