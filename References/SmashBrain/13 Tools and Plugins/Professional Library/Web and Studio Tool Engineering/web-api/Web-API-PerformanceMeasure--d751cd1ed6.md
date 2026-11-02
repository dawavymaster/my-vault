---
title: MDN — PerformanceMeasure
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMeasure
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 897955e75760496029f5da9c70844b50cb4ebc6128f32c1fe8d2b25f8576ecd9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — PerformanceMeasure

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Performance: measure() method](Web-API-Performance-measure--e52eee52b7.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: name property](Web-API-PerformanceEntry-name--186f495e5e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMeasure) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancemeasure/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancemeasure/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceMeasure`

## Reference text

*[worker availability: see upstream page]*

**`PerformanceMeasure`** is an _abstract_ interface for [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) objects with an [entryType](Web-API-PerformanceEntry-entryType--775e676772.md) of `"measure"`. Entries of this type are created by calling [performance.measure()](Web-API-Performance-measure--e52eee52b7.md) to add a _named_ [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) (the _measure_) between two _marks_ to the browser's _performance timeline_.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMeasure)

## Instance properties

- [PerformanceMeasure.detail](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMeasure/detail) *[read-only]*
  - : Contains arbitrary metadata about the measure.

This interface extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties by qualifying/constraining the properties as follows:

- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]*
  - : Returns `"measure"`.
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]*
  - : Returns the name given to the measure when it was created via a call to [performance.measure()](Web-API-Performance-measure--e52eee52b7.md).
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]*
  - : Returns a [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) given to the measure when [performance.measure()](Web-API-Performance-measure--e52eee52b7.md) was called.
- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) that is the duration of the measure (typically, the measure's end mark timestamp minus its start mark timestamp).

## Instance methods

This interface has no methods.

## Examples

See the example in [Using the User Timing API](Web-API-Performance_API-User_timing--66cfae260d.md).

Chrome DevTools uses `performance.measure()` and in particular a structured `detail` property as part of its extensibility API that surfaces these in custom tracks in performance traces. See the example in [Performance: measure() method](Web-API-Performance-measure--e52eee52b7.md) page and the [Chrome's extensibility API documentation](https://developer.chrome.com/docs/devtools/performance/extension#inject_your_data_with_the_user_timings_api) for more information and examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMeasure)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMeasure)

## See also

- [User Timing (Overview)](Web-API-Performance_API-User_timing--66cfae260d.md)
- [Using the User Timing API](Web-API-Performance_API-User_timing--66cfae260d.md)
