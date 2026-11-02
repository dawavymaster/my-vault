---
title: MDN — PerformanceScriptTiming
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c557f8631bfb8f7246db1208a94f107064a2a7456c219b3b6e35d7626376d2b1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 469
upstream_status:
- experimental
---

# MDN — PerformanceScriptTiming

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: name property](Web-API-PerformanceEntry-name--186f495e5e.md) · [PerformanceEntry: startTime property](Web-API-PerformanceEntry-startTime--6d350bb58f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancescripttiming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancescripttiming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceScriptTiming`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming)

The **`PerformanceScriptTiming`** interface is specified in the Long Animation Frames API and provides metrics on individual scripts that contribute to long animation frames (LoAFs).

`PerformanceScriptTiming` inherits from [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming)

## Instance properties

This interface extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties for long animation frame performance entries:

- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the elapsed time in milliseconds between the start and end of the script's execution.
- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]* *[experimental]*
  - : Returns the entry type, which is always `"script"`.
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]* *[experimental]*
  - : Returns the entry name, which is always `"script"`.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time when the script execution started, in milliseconds.

This interface also supports the following properties:

- [PerformanceScriptTiming.executionStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/executionStart) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the time when the script compilation finished and execution started.
- [PerformanceScriptTiming.forcedStyleAndLayoutDuration](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/forcedStyleAndLayoutDuration) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the total time spent, in milliseconds, by the script processing forced layout/style. See [Avoid layout thrashing](https://web.dev/articles/avoid-large-complex-layouts-and-layout-thrashing#avoid_layout_thrashing) to understand what causes this.
- [PerformanceScriptTiming.invoker](Web-API-PerformanceScriptTiming-invoker--63551e6860.md) *[read-only]* *[experimental]*
  - : Returns a string value indicating the identity of the feature that, when invoked, ran the script.
- [PerformanceScriptTiming.invokerType](Web-API-PerformanceScriptTiming-invokerType--e40ce9c30c.md) *[read-only]* *[experimental]*
  - : Returns a string value indicating the type of feature that, when invoked, ran the script.
- [PerformanceScriptTiming.pauseDuration](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/pauseDuration) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the total time, in milliseconds, spent by the script on "pausing" synchronous operations (for example, [Window.alert()](Web-API-Window-alert--b0356be752.md) calls or synchronous [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)s).
- [PerformanceScriptTiming.sourceCharPosition](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/sourceCharPosition) *[read-only]* *[experimental]*
  - : Returns a number representing the script character position of the script feature that contributed to the LoAF.
- [PerformanceScriptTiming.sourceFunctionName](Web-API-PerformanceScriptTiming-sourceFunctionName--bdf2536a29.md) *[read-only]* *[experimental]*
  - : Returns a string representing the name of the function that contributed to the LoAF.
- [PerformanceScriptTiming.sourceURL](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/sourceURL) *[read-only]* *[experimental]*
  - : Returns a string representing the URL of the script.
- [PerformanceScriptTiming.window](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/window) *[read-only]* *[experimental]*
  - : Returns a reference to a [Window](Web-API-Window--0813be973f.md) object representing the `window` of the container (i.e., either the top-level document or an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)) in which the LoAF-causing script was executed.
- [PerformanceScriptTiming.windowAttribution](Web-API-PerformanceScriptTiming-windowAttribution--ac356b9793.md) *[read-only]* *[experimental]*
  - : Returns an enumerated value describing the relationship of the container (i.e., either the top-level document or an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)) in which the LoAF-causing script was executed, relative to the window running the current document.

## Instance methods

- [PerformanceScriptTiming.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `PerformanceScriptTiming` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Description

Long animation frames (LoAFs) are rendering updates that are delayed beyond 50ms. LoAFs can result in slow user interface (UI) updates, making controls appear unresponsive and causing [janky](https://developer.mozilla.org/en-US/docs/Glossary/Jank) (non-smooth) animated effects and scrolling. This often leads to user frustration.

The `PerformanceScriptTiming` interface (instances of which are accessed via the [PerformanceLongAnimationFrameTiming.scripts](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/scripts) property) provides the following granular set of information on individual scripts that contribute to LoAFs, allowing developers to narrow down their root causes:

- A detailed set of timestamps for each script.
- The identity and type of the invoker, i.e., the feature that, when invoked, ran the script.
- Detailed information on each script source file, including the URL, and the function name and character position that contributed to the LoAF.

## Examples

See [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md) for examples related to the Long Animation Frames API.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming)

## See also

- [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md)
- [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md)
