---
title: MDN — Long animation frame timing
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Long_animation_frame_timing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a674aac0e55b2762544b4a2b2b66cdd26a1cb869ef1623e6a3a4d4f79008adb1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1484
---

# MDN — Long animation frame timing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Long_animation_frame_timing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance_api/long_animation_frame_timing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance_api/long_animation_frame_timing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Performance API](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Long_animation_frame_timing)

**Long animation frames** (LoAFs) can impact the user experience of a website. They can cause slow user interface (UI) updates, resulting in seemingly unresponsive controls and [janky](https://developer.mozilla.org/en-US/docs/Glossary/Jank) (or non-smooth) animated effects and scrolling, leading to user frustration. The [Long Animation Frames API](https://w3c.github.io/long-animation-frames/) allows developers to get information about the long animation frames and better understand their root causes. This article shows how to use the Long Animation Frames API.

## What is a long animation frame?

A long animation frame — or LoAF — is a rendering update that is delayed beyond 50ms.

Good responsiveness means that a page responds quickly to interactions. This involves painting any updates needed by the user in a timely manner and avoiding anything that could block these updates. Google's [Interaction to Next Paint (INP)](https://web.dev/articles/inp) metric, for example, recommends that a website should respond to page interactions (such as clicks or key presses) within 200ms.

For smooth animations, updates need to be fast — for an animation to run at a smooth 60 frames per second, each animation frame should render within around 16ms (1000/60).

## Observing long animation frames

To obtain information on LoAFs and pinpoint troublemakers, you can observe performance timeline entries with an [entryType](Web-API-PerformanceEntry-entryType--775e676772.md) of `"long-animation-frame"` using a standard [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md):

```js
const observer = new PerformanceObserver((list) => {
  console.log(list.getEntries());
});

observer.observe({ type: "long-animation-frame", buffered: true });
```

Previous long animation frames can also be queried, using a method such as [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md):

```js
const loafs = performance.getEntriesByType("long-animation-frame");
```

Be aware, however, that the maximum buffer size for `"long-animation-frame"` entry types is 200, after which new entries are dropped, so using the `PerformanceObserver` approach is recommended.

## Examining `"long-animation-frame"` entries

Performance timeline entries returned with a type of `"long-animation-frame"` are represented by [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md) objects. This object has a [scripts](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/scripts) property containing an array of [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) objects, each one of which contains information about a script that contributed to the long animation frame.

The following is a complete `"long-animation-frame"` performance entry example, containing a single script:

```js
({
  blockingDuration: 0,
  duration: 60,
  entryType: "long-animation-frame",
  firstUIEventTimestamp: 11801.099999999627,
  name: "long-animation-frame",
  paintTime: 11862.400000000373,
  presentationTime: 11863.199999999255,
  renderStart: 11858.800000000745,
  scripts: [
    {
      duration: 45,
      entryType: "script",
      executionStart: 11803.199999999255,
      forcedStyleAndLayoutDuration: 0,
      invoker: "DOMWindow.onclick",
      invokerType: "event-listener",
      name: "script",
      pauseDuration: 0,
      sourceURL: "https://web.dev/js/index-ffde4443.js",
      sourceFunctionName: "myClickHandler",
      sourceCharPosition: 17796,
      startTime: 11803.199999999255,
      window: {
        // …Window object…
      },
      windowAttribution: "self",
    },
  ],
  startTime: 11802.400000000373,
  styleAndLayoutStart: 11858.800000000745,
});
```

Beyond the standard data returned by a [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) entry, this contains the following noteworthy items:

- [blockingDuration](Web-API-PerformanceLongAnimationFrameTiming-blockingDuration--fb9087fe45.md)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the total time in milliseconds for which the main thread was blocked from responding to high priority tasks, such as user input. This is calculated by taking all the [long tasks](Web-API-PerformanceLongTaskTiming--c414724ea8.md) within the LoAF that have a `duration` of more than `50ms`, subtracting `50ms` from each, adding the rendering time to the longest task time, and summing the results.
- [firstUIEventTimestamp](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/firstUIEventTimestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the time of the first UI event — such as a mouse or keyboard event — to be processed during the current animation frame. Note this timestamp can be before the start of this animation frame if there was a delay between the event happening and it being processed.
- [paintTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/paintTime)
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when the rendering phase ended and the animation frame started.
- [presentationTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/presentationTime)
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when the UI update was actually drawn on the screen.
- [renderStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/renderStart)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the start time of the rendering cycle, which includes [Window.requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md) callbacks, style and layout calculation, [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md) callbacks, and [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) callbacks.
- [styleAndLayoutStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/styleAndLayoutStart)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the beginning of the time period spent in style and layout calculations for the current animation frame.
- [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) properties:
  - : Properties providing information on the script(s) that contributed to the LoAF:
    - [script.executionStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/executionStart)
      - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the time when the script compilation finished and execution started.
    - [script.forcedStyleAndLayoutDuration](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/forcedStyleAndLayoutDuration)
      - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the total time spent, in milliseconds, by the script processing forced layout/style. See [Avoid layout thrashing](https://web.dev/articles/avoid-large-complex-layouts-and-layout-thrashing#avoid_layout_thrashing) to understand what causes this.
    - [script.invoker](Web-API-PerformanceScriptTiming-invoker--63551e6860.md) and [script.invokerType](Web-API-PerformanceScriptTiming-invokerType--e40ce9c30c.md)
      - : String values indicating how the script was called (for example, `"IMG#id.onload"` or `"Window.requestAnimationFrame"`) and the script entry point type (for example, `"event-listener"` or `"resolve-promise"`).
    - [script.pauseDuration](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/pauseDuration)
      - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the total time, in milliseconds, spent by the script on "pausing" synchronous operations (for example, [Window.alert()](Web-API-Window-alert--b0356be752.md) calls or synchronous [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)s).
    - [script.sourceCharPosition](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/sourceCharPosition), [script.sourceFunctionName](Web-API-PerformanceScriptTiming-sourceFunctionName--bdf2536a29.md), and [script.sourceURL](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/sourceURL)
      - : Values representing the script character position, function name, and script URL, respectively. It is important to note that the reported function name will be the "entry point" of the script (i.e., the top level of the stack), and not any specific slow sub-function.

        For example, if an event handler calls a top-level function, which in turn calls a slow sub-function, the `source*` fields will report the top-level function's name and location, not the slow sub-function. This is because of performance reasons — a full stack trace is costly.

    - [script.windowAttribution](Web-API-PerformanceScriptTiming-windowAttribution--ac356b9793.md) a [script.window](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/window)
      - : An enumerated value describing the relationship of the container (i.e., either the top-level document or and [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)) this script was executed in to the top-level document, and a reference to its [Window](Web-API-Window--0813be973f.md) object.

    > [!NOTE]
    > Script attribution is provided only for scripts running in the main thread of a page, including same-origin `<iframe>`s. However, cross-origin `<iframe>`s, [web workers](Web-API-Web_Workers_API--375311b38e.md), [service workers](Web-API-Service_Worker_API--dd1581f80f.md), and [extension](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions) code will not have script attribution in long animation frames, even if they impact the duration of one.

## Calculating timestamps

The timestamps provided in the [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md) class allow several further useful timings to be calculated for the long animation frame:

| Timing                            | Calculation                                                              |
| --------------------------------- | ------------------------------------------------------------------------ |
| Start time                        | `startTime`                                                              |
| End time                          | `startTime + duration` (or `paintTime`/`presentationTime`)               |
| Work duration                     | `renderStart ? renderStart - startTime : duration`                       |
| Render duration                   | `renderStart ? (startTime + duration) - renderStart : 0`                 |
| Render: Pre-layout duration       | `styleAndLayoutStart ? styleAndLayoutStart - renderStart : 0`            |
| Render: Style and Layout duration | `styleAndLayoutStart ? (startTime + duration) - styleAndLayoutStart : 0` |

## Examples

### Long Animation Frames API feature detection

You can test whether the Long Animation Frames API is supported using [PerformanceObserver.supportedEntryTypes](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/supportedEntryTypes_static):

```js
if (PerformanceObserver.supportedEntryTypes.includes("long-animation-frame")) {
  // Monitor LoAFs
}
```

### Reporting LoAFs above a certain threshold

While LoAF thresholds are fixed at 50ms, this may lead to a large volume of reports when you first start performance optimization work. Initially, you may want to report LoAFs at a higher threshold value and gradually decrease the threshold as you improve the site and remove the worst LoAFs. The following code could be used to capture LoAFs above a specific threshold for further analysis (for example, by sending them back to an analytics endpoint):

```js
const REPORTING_THRESHOLD_MS = 150;

const observer = new PerformanceObserver((list) => {
  for (const entry of list.getEntries()) {
    if (entry.duration > REPORTING_THRESHOLD_MS) {
      // Example here logs to console; real code could send to analytics endpoint
      console.log(entry.paintTime);
      console.log(entry.presentationTime);
    }
  }
});

observer.observe({ type: "long-animation-frame", buffered: true });
```

Long animation frame entries can be quite large; therefore, think carefully about what data from each entry should be sent to analytics. For example, the summary times of the entries and the script URLs might be enough for what you need.

### Observing the longest animation frames

You may wish to only collect data on the longest animation frames (say the top 5 or 10), to reduce the volume of data that needs to be collected. This could be handled as follows:

```js
MAX_LOAFS_TO_CONSIDER = 10;
let longestBlockingLoAFs = [];

const observer = new PerformanceObserver((list) => {
  longestBlockingLoAFs = longestBlockingLoAFs
    .concat(list.getEntries())
    .sort((a, b) => b.blockingDuration - a.blockingDuration)
    .slice(0, MAX_LOAFS_TO_CONSIDER);
});
observer.observe({ type: "long-animation-frame", buffered: true });

// Report data on visibilitychange event
document.addEventListener("visibilitychange", () => {
  // Example here logs to console; real code could send to analytics endpoint
  console.log(longestBlockingLoAFs);
});
```

### Reporting long animation frames with interactions

Another useful technique is to send the largest LoAF entries where an interaction occurred during the frame, which can be detected by the presence of a [firstUIEventTimestamp](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongAnimationFrameTiming/firstUIEventTimestamp) value.

The following code logs all LoAF entries greater than 150ms where an interaction occurred during the frame. You could choose a higher or lower value depending on your needs.

```js
const REPORTING_THRESHOLD_MS = 150;

const observer = new PerformanceObserver((list) => {
  for (const entry of list.getEntries()) {
    if (
      entry.duration > REPORTING_THRESHOLD_MS &&
      entry.firstUIEventTimestamp > 0
    ) {
      // Example here logs to console; real code could send to analytics endpoint
      console.log(entry);
    }
  }
});

observer.observe({ type: "long-animation-frame", buffered: true });
```

### Identifying common script patterns in long animation frames

An alternative strategy is to look at which scripts appear most often in LoAF entries. Data could be reported at the level of a script and/or character position to identify the most problematic scripts. This is useful in cases where themes or plugins causing performance issues are used across multiple sites.

The execution times of common scripts (or third-party origins) in LoAFs could be summed up and reported back to identify common contributors to LoAFs across a site or a collection of sites.

For example, to group scripts by URL and show total duration:

```js
const observer = new PerformanceObserver((list) => {
  const allScripts = list.getEntries().flatMap((entry) => entry.scripts);
  const scriptSource = [
    ...new Set(allScripts.map((script) => script.sourceURL)),
  ];
  const scriptsBySource = scriptSource.map((sourceURL) => [
    sourceURL,
    allScripts.filter((script) => script.sourceURL === sourceURL),
  ]);
  const processedScripts = scriptsBySource.map(([sourceURL, scripts]) => ({
    sourceURL,
    count: scripts.length,
    totalDuration: scripts.reduce(
      (subtotal, script) => subtotal + script.duration,
      0,
    ),
  }));
  processedScripts.sort((a, b) => b.totalDuration - a.totalDuration);
  // Example here logs to console; real code could send to analytics endpoint
  console.table(processedScripts);
});

observer.observe({ type: "long-animation-frame", buffered: true });
```

## Comparing with the Long Tasks API

The Long Animation Frames API was preceded by the [Long Tasks API](https://w3c.github.io/longtasks/) (see [PerformanceLongTaskTiming](Web-API-PerformanceLongTaskTiming--c414724ea8.md)). Both the APIs have a similar purpose and usage — exposing information about [long tasks](https://developer.mozilla.org/en-US/docs/Glossary/Long_task) that block the main thread for 50ms or more.

Cutting down the number of long tasks that occur on your website is useful because long tasks can cause responsiveness issues. For example, if a user clicks a button while the main thread is dealing with a long task, the UI response to the click will be delayed until the long task is completed. Conventional wisdom is to break up long tasks into multiple smaller tasks so that important interactions can be handled in between.

However, the Long Tasks API has its limitations:

- An animation frame could be composed of several tasks that fall below the 50ms threshold, yet still collectively block the main thread. The Long Animation Frames API solves this by considering the animation frame as a whole.
- The [PerformanceLongTaskTiming](Web-API-PerformanceLongTaskTiming--c414724ea8.md) entry type exposes more limited information than the [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md) type — it can tell you the container where a long task happened, but not the script or function that caused it, for example.
- The Long Tasks API provides an incomplete view, as it may exclude some important tasks. Some updates (rendering, for example) happen in separate tasks that ideally should be included together with the preceding execution that caused that update to accurately measure the "total work" for that interaction.

## See also

- [Optimize long tasks](https://web.dev/articles/optimize-long-tasks) on web.dev (2024)
- [Where long tasks fall short](https://github.com/w3c/long-animation-frames#where-long-tasks-fall-short), Long Animation Frames API explainer (2024)
