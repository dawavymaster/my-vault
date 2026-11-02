---
title: MDN — PerformanceMark
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMark
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3fec77f2b60aa60c410ba5f55fba893659c4faaf075ea08fa074f83666718c01
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — PerformanceMark

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Performance: mark() method](Web-API-Performance-mark--6bdae5f863.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: name property](Web-API-PerformanceEntry-name--186f495e5e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMark) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancemark/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancemark/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceMark`

## Reference text

*[worker availability: see upstream page]*

**`PerformanceMark`** is an interface for [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) objects with an [entryType](Web-API-PerformanceEntry-entryType--775e676772.md) of `"mark"`.

Entries of this type are typically created by calling [performance.mark()](Web-API-Performance-mark--6bdae5f863.md) to add a _named_ [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) (the _mark_) to the browser's performance timeline. To create a performance mark that isn't added to the browser's performance timeline, use the constructor.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMark)

## Constructor

- [PerformanceMark()](Web-API-PerformanceMark-PerformanceMark--4842786cff.md)
  - : Creates a new `PerformanceMark` object that isn't added to the browser's performance timeline.

## Instance properties

- [PerformanceMark.detail](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMark/detail) *[read-only]*
  - : Contains arbitrary metadata about the measure.

This interface extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties by qualifying/constraining the properties as follows:

- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]*
  - : Returns `"mark"`.
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]*
  - : Returns the name given to the mark when it was created via a call to [performance.mark()](Web-API-Performance-mark--6bdae5f863.md).
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]*
  - : Returns the [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when [performance.mark()](Web-API-Performance-mark--6bdae5f863.md) was called.
- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]*
  - : Returns `0`. (A mark has no _duration_.)

## Instance methods

This interface has no methods.

## Examples

See the example in [Using the User Timing API](Web-API-Performance_API-User_timing--66cfae260d.md).

Chrome DevTools uses `performance.mark()` and in particular a structured `detail` property as part of its extensibility API that surfaces these in custom tracks in performance traces. See the example in [Performance: mark() method](Web-API-Performance-mark--6bdae5f863.md) page and the [Chrome's extensibility API documentation](https://developer.chrome.com/docs/devtools/performance/extension#inject_your_data_with_the_user_timings_api) for more information and examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMark)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMark)

## See also

- [User Timing (Overview)](Web-API-Performance_API-User_timing--66cfae260d.md)
- [Using the User Timing API](Web-API-Performance_API-User_timing--66cfae260d.md)
