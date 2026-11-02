---
title: MDN — Performance
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Performance
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 96bf331565d4afb658a0700309f376d21f449910127279af387ed2263cf51070
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 381
---

# MDN — Performance

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interaction to Next Paint (INP)](../glossary/Glossary-Interaction_to_next_paint--8408640619.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [EventCounts](Web-API-EventCounts--ca41efa52c.md) · [Performance: clearResourceTimings() method](Web-API-Performance-clearResourceTimings--fb7b05869d.md) · [Performance: getEntries() method](Web-API-Performance-getEntries--2d7171829b.md) · [Performance: getEntriesByName() method](Web-API-Performance-getEntriesByName--44847edc35.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Performance) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Performance`

## Reference text

*[worker availability: see upstream page]*

The **`Performance`** interface provides access to performance-related information for the current page.

Performance entries are specific to each execution context. You can access performance information for code running in a window via [Window.performance](https://developer.mozilla.org/en-US/docs/Web/API/Window/performance), and for code running in a worker via [WorkerGlobalScope.performance](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/performance).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance)

## Instance properties

_The `Performance` interface doesn't inherit any properties._

- [Performance.eventCounts](https://developer.mozilla.org/en-US/docs/Web/API/Performance/eventCounts) *[read-only]*
  - : An [EventCounts](Web-API-EventCounts--ca41efa52c.md) map containing the number of events which have been dispatched per event type.
- [Performance.interactionCount](https://developer.mozilla.org/en-US/docs/Web/API/Performance/interactionCount) *[read-only]*
  - : The number of real-user interactions that have occurred on the page, which is useful when calculating [Interaction to Next Paint (INP)](../glossary/Glossary-Interaction_to_next_paint--8408640619.md).
- [Performance.navigation](https://developer.mozilla.org/en-US/docs/Web/API/Performance/navigation) *[read-only]* *[deprecated]*
  - : A legacy [PerformanceNavigation](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigation) object that provides useful context about the operations included in the times listed in `timing`, including whether the page was a load or a refresh, how many redirections occurred, and so forth.
- [Performance.timing](https://developer.mozilla.org/en-US/docs/Web/API/Performance/timing) *[read-only]* *[deprecated]*
  - : A legacy [PerformanceTiming](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTiming) object containing latency-related performance information.
- [Performance.memory](https://developer.mozilla.org/en-US/docs/Web/API/Performance/memory) *[read-only]* [Upstream template: Non-standard_Inline] *[deprecated]*
  - : A _non-standard_ extension added in Chrome, this property provides an object with basic memory usage information. _You **should not use** this non-standard API._
- [Performance.timeOrigin](Web-API-Performance-timeOrigin--5950c71a45.md) *[read-only]*
  - : Returns the high resolution timestamp of the start time of the performance measurement.

## Instance methods

_The `Performance` interface doesn't inherit any methods._

- [Performance.clearMarks()](https://developer.mozilla.org/en-US/docs/Web/API/Performance/clearMarks)
  - : Removes the given _mark_ from the browser's performance entry buffer.
- [Performance.clearMeasures()](https://developer.mozilla.org/en-US/docs/Web/API/Performance/clearMeasures)
  - : Removes the given _measure_ from the browser's performance entry buffer.
- [Performance.clearResourceTimings()](Web-API-Performance-clearResourceTimings--fb7b05869d.md)
  - : Removes all [performance entries](Web-API-PerformanceEntry--eb97e43d79.md) with an [entryType](Web-API-PerformanceEntry-entryType--775e676772.md) of `"resource"` from the browser's performance data buffer.
- [Performance.getEntries()](Web-API-Performance-getEntries--2d7171829b.md)
  - : Returns a list of [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) objects based on the given _filter_.
- [Performance.getEntriesByName()](Web-API-Performance-getEntriesByName--44847edc35.md)
  - : Returns a list of [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) objects based on the given _name_ and _entry type_.
- [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md)
  - : Returns a list of [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) objects of the given _entry type_.
- [Performance.mark()](Web-API-Performance-mark--6bdae5f863.md)
  - : Creates a [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) in the browser's _performance entry buffer_ with the given name.
- [Performance.measure()](Web-API-Performance-measure--e52eee52b7.md)
  - : Creates a named [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) in the browser's performance entry buffer between two specified marks (known as the _start mark_ and _end mark_, respectively).
- [Performance.measureUserAgentSpecificMemory()](Web-API-Performance-measureUserAgentSpecificMemory--54ee783a02.md) *[experimental]*
  - : Estimates the memory usage of a web application including all its iframes and workers.
- [Performance.now()](Web-API-Performance-now--d52a9670c0.md)
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the number of milliseconds elapsed since a reference instant.
- [Performance.setResourceTimingBufferSize()](https://developer.mozilla.org/en-US/docs/Web/API/Performance/setResourceTimingBufferSize)
  - : Sets the browser's resource timing buffer size to the specified number of `"resource"` [type](Web-API-PerformanceEntry-entryType--775e676772.md) [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) objects.
- [Performance.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/Performance/toJSON)
  - : Returns a JSON-serializable plain object representing the `Performance` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Events

Listen to these events using `addEventListener()` or by assigning an event listener to the `oneventname` property of this interface.

- [resourcetimingbufferfull](https://developer.mozilla.org/en-US/docs/Web/API/Performance/resourcetimingbufferfull_event)
  - : Fired when the browser's [resource timing buffer](https://developer.mozilla.org/en-US/docs/Web/API/Performance/setResourceTimingBufferSize) is full.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance)
