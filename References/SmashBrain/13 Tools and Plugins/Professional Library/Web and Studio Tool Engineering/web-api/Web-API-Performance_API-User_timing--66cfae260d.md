---
title: MDN — User timing
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/User_timing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2f75bf9f720b816ebe76350e23438eecc5532fd9673ed432382254ae940e7f13
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 778
---

# MDN — User timing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Event: timeStamp property](Web-API-Event-timeStamp--23de4a67ec.md) · [Performance](Web-API-Performance--756d1d4876.md) · [Performance: getEntries() method](Web-API-Performance-getEntries--2d7171829b.md) · [Performance: getEntriesByName() method](Web-API-Performance-getEntriesByName--44847edc35.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/User_timing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance_api/user_timing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance_api/user_timing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Performance API](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/User_timing)

User Timing is part of the Performance API and allows you to measure the performance of applications using [high-precision timestamps](Web-API-DOMHighResTimeStamp--f5e466eace.md) that are part of the browser's performance timeline.
There are two types of timing performance entries:

- [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) entries are marks that you can name and add at any location in an application.
- [PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md) entries are time measurements between two marks.

## What is User Timing?

The browser provides certain information (called _performance entries_) to the browser's performance timeline for you. This includes, for example, entries provided by the [Resource Timing API](Web-API-Performance_API-Resource_timing--1b80352855.md) that determine the time it takes to fetch a resource like an image.

The browser, however, cannot determine what is going on in your application. For example, when a user clicks a button or performs a specific task within your application, there is no high-precision performance measurement. The User Timing API is an extension to the browser's performance timeline and helps you to measure and record performance data that is custom to your application.

The advantage of using this API, over calls to [Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md) or [performance.now()](Web-API-Performance-now--d52a9670c0.md), is that you can give the markers a name and that it integrates well with performance tooling. Browser's developer tools can display performance marks in Performance Panels, and it also works with other performance APIs like [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) objects.

## Adding performance markers

As a first step to start measuring the performance of your app's functionality, you need to add named performance markers at important places in your code. Ideally, you go through your codebase and determine critical paths and important tasks for which you want to ensure they can be performed fast.

The [performance.mark()](Web-API-Performance-mark--6bdae5f863.md) method is used to create a [PerformanceMark](Web-API-PerformanceMark--828fc97042.md). The method takes one argument, the `name` of the mark, as shown in the following example.

```js
// Place at a location in the code that starts login
performance.mark("login-started");

// Place at a location in the code that finishes login
performance.mark("login-finished");
```

If the `name` argument isn't enough, `mark()` is configurable using an options object where you can put additional information in the `detail` property, which can be of any type. You can also set a different `startTime` if needed. In the following code, the `startTime` is set to `12.5`, and additional information, like the HTML element used, is provided with `detail`.

```js
performance.mark("login-started", {
  startTime: 12.5,
  detail: { htmlElement: myElement.id },
});
```

## Measuring duration between markers

Now that you added markers to your application, you can measure the time between them.

The [Performance.measure()](Web-API-Performance-measure--e52eee52b7.md) method is used to create a [PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md) object. It accepts a `name` parameter, used to identify the measure, and two marks, `start` and `end`, that it should measure between. The following example creates a `"login-duration"` measure and measures between the start and the finish of the login process.

The object then has a `duration` property which calculates the end mark timestamp minus the start mark timestamp for you. For example, you can log this value or send it to some analytics endpoint.

```js
const loginMeasure = performance.measure(
  "login-duration",
  "login-started",
  "login-finished",
);

console.log(loginMeasure.duration);
```

The [Performance.measure()](Web-API-Performance-measure--e52eee52b7.md) method is also configurable using an options object, so you can do more advanced measurements or provide additional information using the `detail` property.

For example, you can use the [`event.timestamp`](Web-API-Event-timeStamp--23de4a67ec.md) property from a [`click` event](Web-API-Element-click_event--d744aafd10.md) to know exactly when a user clicked login and measure that to the point in time when the UI was updated, which is the `"login-finished"` marker here.

```js
loginButton.addEventListener("click", (clickEvent) => {
  fetch(loginURL).then((data) => {
    renderLoggedInUser(data);

    const marker = performance.mark("login-finished");

    performance.measure("login-click", {
      detail: { htmlElement: myElement.id },
      start: clickEvent.timeStamp,
      end: marker.startTime,
    });
  });
});
```

## Observing performance measures

The preferred way to get notified about your custom performance measures is the use of [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) objects. Performance observers allow you to subscribe passively to performance marks and measures as they happen.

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

For more information, see [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md).

## Retrieving markers and measures

There are many different performance entries in the browser's performance timeline. Some are added by the browser, and some might be added by you, like the login markers and measures from the examples above.

To retrieve performance marks and measures at a single point in time, the [Performance](Web-API-Performance--756d1d4876.md) interface provides three methods, as shown below.

> [!NOTE]
> The methods below do not notify you about new performance markers; you will only get markers that have been created when you call these methods.
> See the section [Observing performance measures](#observing_performance_measures) above for receiving notifications about new metrics as they become available using a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md). Usually, using performance observers is the preferred way to get performance markers and measures.

The [performance.getEntries()](Web-API-Performance-getEntries--2d7171829b.md) method gets all performance entries. You can filter them as needed.

```js
const entries = performance.getEntries();
entries.forEach((entry) => {
  if (entry.entryType === "mark") {
    console.log(`${entry.name}'s startTime: ${entry.startTime}`);
  }
  if (entry.entryType === "measure") {
    console.log(`${entry.name}'s duration: ${entry.duration}`);
  }
});
```

The [performance.getEntriesByType(entryType)](Web-API-Performance-getEntriesByType--efaadc9085.md) method filters the entries by type already.

```js
const marks = performance.getEntriesByType("mark");
marks.forEach((entry) => {
  console.log(`${entry.name}'s startTime: ${entry.startTime}`);
});

const measures = performance.getEntriesByType("measure");
measures.forEach((entry) => {
  console.log(`${entry.name}'s duration: ${entry.duration}`);
});
```

The [performance.getEntriesByName(name, entryType)](Web-API-Performance-getEntriesByName--44847edc35.md) method allows you to get specific marks or measures by name.

```js
// Log all marks named "debug-marks"
const debugMarks = performance.getEntriesByName("debug-mark", "mark");
debugMarks.forEach((entry) => {
  console.log(`${entry.name}'s startTime: ${entry.startTime}`);
});
```

## Removing markers and measures

To clean up all performance marks or measures, or just specific entries, the following methods are available:

- [`performance.clearMarks()`](https://developer.mozilla.org/en-US/docs/Web/API/Performance/clearMarks)
- [`performance.clearMeasures()`](https://developer.mozilla.org/en-US/docs/Web/API/Performance/clearMeasures)

```js
// Clear all marks
performance.clearMarks();

// Removes the marker with the name "myMarker"
performance.clearMarks("myMarker");

// Clear all measures
performance.clearMeasures();

// Removes the measure with the name "myMeasure"
performance.clearMeasures("myMeasure");
```

## See also

- [Performance](Web-API-Performance--756d1d4876.md)
- [PerformanceMark](Web-API-PerformanceMark--828fc97042.md)
- [PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md)
- [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md)
- [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md)
