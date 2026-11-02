---
title: MDN — TaskAttributionTiming
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TaskAttributionTiming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e1e105e35c73297c1cd667a6bab1dc73fc0f30906ab8f18add609fd10b795061
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
upstream_status:
- experimental
---

# MDN — TaskAttributionTiming

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: name property](Web-API-PerformanceEntry-name--186f495e5e.md) · [PerformanceEntry: startTime property](Web-API-PerformanceEntry-startTime--6d350bb58f.md) · [PerformanceLongTaskTiming](Web-API-PerformanceLongTaskTiming--c414724ea8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TaskAttributionTiming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/taskattributiontiming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/taskattributiontiming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TaskAttributionTiming`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/TaskAttributionTiming)

The **`TaskAttributionTiming`** interface returns information about the work involved in a long task and its associate frame context. The frame context, also called the container, is the iframe, embed or object that is being implicated, on the whole, for a long task.

You usually work with `TaskAttributionTiming` objects when observing [long tasks](Web-API-PerformanceLongTaskTiming--c414724ea8.md).

`TaskAttributionTiming` inherits from [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskAttributionTiming)

## Instance properties

This interface extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties for event timing performance entry types by qualifying them as follows:

- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]* *[experimental]*
  - : Always returns `0`, as `duration` is not applicable for this interface.
- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]* *[experimental]*
  - : Always returns `taskattribution`.
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]* *[experimental]*
  - : Always returns `"unknown"`.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]* *[experimental]*
  - : Always returns `0`.

This interface also supports the following properties:

- [TaskAttributionTiming.containerType](https://developer.mozilla.org/en-US/docs/Web/API/TaskAttributionTiming/containerType) *[read-only]* *[experimental]*
  - : Returns the type of frame container, one of `iframe`, `embed`, or `object`.
- [TaskAttributionTiming.containerSrc](https://developer.mozilla.org/en-US/docs/Web/API/TaskAttributionTiming/containerSrc) *[read-only]* *[experimental]*
  - : Returns the container's `src` attribute.
- [TaskAttributionTiming.containerId](https://developer.mozilla.org/en-US/docs/Web/API/TaskAttributionTiming/containerId) *[read-only]* *[experimental]*
  - : Returns the container's `id` attribute.
- [TaskAttributionTiming.containerName](https://developer.mozilla.org/en-US/docs/Web/API/TaskAttributionTiming/containerName) *[read-only]* *[experimental]*
  - : Returns the container's `name` attribute.

## Instance methods

- [TaskAttributionTiming.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/TaskAttributionTiming/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `TaskAttributionTiming` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskAttributionTiming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskAttributionTiming)

## See also

- [PerformanceLongTaskTiming](Web-API-PerformanceLongTaskTiming--c414724ea8.md)
