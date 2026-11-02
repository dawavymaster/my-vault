---
title: MDN — PerformanceLongAnimationFrameTiming
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 97bfeed7b4fa1c87f6304029f4aaf4b8bea4fb16c971b647ec26610efa6d867d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 412
upstream_status:
- experimental
---

# MDN — PerformanceLongAnimationFrameTiming

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: name property](Web-API-PerformanceEntry-name--186f495e5e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancelonganimationframetiming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancelonganimationframetiming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceLongAnimationFrameTiming`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming)

The **`PerformanceLongAnimationFrameTiming`** interface is specified in the Long Animation Frames API and provides metrics on long animation frames (LoAFs) that occupy rendering and block other tasks from being executed.

`PerformanceLongAnimationFrameTiming` inherits from [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming)

## Instance properties

This interface directly defines the following properties:

- [PerformanceLongAnimationFrameTiming.blockingDuration](Web-API-PerformanceLongAnimationFrameTiming-blockingDuration--fb9087fe45.md) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the total time in milliseconds that the main thread was blocked from responding to high priority tasks, such as user input. This is calculated by taking all the [long tasks](Web-API-PerformanceLongTaskTiming--c414724ea8.md) within the LoAF that have a `duration` of more than `50ms`, subtracting `50ms` from each, adding the rendering time to the longest task time, and summing the results.
- [PerformanceLongAnimationFrameTiming.firstUIEventTimestamp](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/firstUIEventTimestamp) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the time of the first UI event — such as a mouse or keyboard event — to be queued during the current animation frame.
- [PerformanceLongAnimationFrameTiming.paintTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/paintTime) *[read-only]* *[experimental]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when the rendering phase ended and the animation frame started.
- [PerformanceLongAnimationFrameTiming.presentationTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/presentationTime) *[read-only]* *[experimental]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when the UI update was actually drawn on the screen.
- [PerformanceLongAnimationFrameTiming.renderStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/renderStart) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the start time of the rendering cycle, which includes [Window.requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md) callbacks, style and layout calculation, [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md) callbacks, and [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) callbacks.
- [PerformanceLongAnimationFrameTiming.scripts](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/scripts) *[read-only]* *[experimental]*
  - : Returns an array of [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) instances.
- [PerformanceLongAnimationFrameTiming.styleAndLayoutStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/styleAndLayoutStart) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the beginning of the time period spent in style and layout calculations for the current animation frame.

It also extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties, qualifying and constraining them as described:

- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time taken in milliseconds to process the LoAF in its entirety.
- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]* *[experimental]*
  - : Returns the entry type, which is always `"long-animation-frame"`.
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]* *[experimental]*
  - : Returns the entry name, which is always `"long-animation-frame"`.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time when the animation frame started.

## Instance methods

- [PerformanceLongAnimationFrameTiming.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `PerformanceLongAnimationFrameTiming` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Description

Long animation frames (LoAFs) are rendering updates that are delayed beyond 50ms. LoAFs can result in slow user interface (UI) updates, making controls appear unresponsive and causing [janky](https://developer.mozilla.org/en-US/docs/Glossary/Jank) (non-smooth) animated effects and scrolling. This often leads to user frustration.

The `PerformanceLongAnimationFrameTiming` interface provides the following granular set of information on LoAFs, allowing developers to narrow down their root causes:

- A detailed set of timestamps for each LoAF.
- Detailed information on each script that contributed to creating the LoAF, via the [PerformanceLongAnimationFrameTiming.scripts](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/scripts) property. This returns an array of [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) objects, one for each script.

## Examples

See [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md) for examples related to the Long Animation Frames API.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming)

## See also

- [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md)
- [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md)
