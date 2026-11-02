---
title: MDN — PerformancePaintTiming
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformancePaintTiming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 513d784280809d4283c9112b54dbcdd7ecd781250a87ab247b397ad47c583fd2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 377
---

# MDN — PerformancePaintTiming

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformancePaintTiming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancepainttiming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancepainttiming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformancePaintTiming`

## Reference text

The **`PerformancePaintTiming`** interface provides timing information about "paint" (also called "render") operations during web page construction. "Paint" refers to conversion of the render tree to on-screen pixels.

There are two key paint moments this API provides:

- [First Paint](https://developer.mozilla.org/en-US/docs/Glossary/First%20Paint) (FP): Time when anything is rendered. Note that the marking of the first paint is optional, not all user agents report it.
- [First Contentful Paint](https://developer.mozilla.org/en-US/docs/Glossary/First%20Contentful%20Paint) (FCP): Time when the first [contentful paint](https://developer.mozilla.org/en-US/docs/Glossary/Contentful%20paint) — the first bit of DOM text or image content is rendered.

A third key paint moment is provided by the [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) API:

- [Largest Contentful Paint](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20Contentful%20Paint) (LCP): Render time of the largest image or text block visible within the viewport, recorded from when the page first begins to load.

The data this API provides helps you minimize the time that users have to wait before they can see the site's content start to appear. Decreasing the time until these key paint moments make sites feel more responsive, performant, and engaging for your users.

Like other Performance APIs, this API extends [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformancePaintTiming)

## Instance properties

This interface directly defines the following properties:

- [PerformancePaintTiming.paintTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformancePaintTiming/paintTime) *[read-only]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when the rendering phase ended and the paint phase started.
- [PerformancePaintTiming.presentationTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformancePaintTiming/presentationTime) *[read-only]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when the painted pixels were actually drawn on the screen.

It also extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties, qualifying and constraining them as described:

- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]*
  - : Returns `"paint"`.
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]*
  - : Returns either `"first-paint"` or `"first-contentful-paint"`.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when the paint occurred.
- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]*
  - : Returns 0.

## Instance methods

- [PerformancePaintTiming.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformancePaintTiming/toJSON)
  - : Returns a JSON-serializable plain object representing the `PerformancePaintTiming` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Examples

### Getting basic paint timings

Example using a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), which notifies of new `paint` performance entries as they are recorded in the browser's performance timeline. Use the `buffered` option to access entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    console.log(
      `The time to ${entry.name} was ${entry.startTime} milliseconds.`,
    );
    // Logs "The time to first-paint was 386.7999999523163 milliseconds."
    // Logs "The time to first-contentful-paint was 400.6999999284744 milliseconds."
  });
});

observer.observe({ type: "paint", buffered: true });
```

Example using [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md), which only shows `paint` performance entries present in the browser's performance timeline at the time you call this method:

```js
const entries = performance.getEntriesByType("paint");
entries.forEach((entry) => {
  console.log(`The time to ${entry.name} was ${entry.startTime} milliseconds.`);
  // Logs "The time to first-paint was 386.7999999523163 milliseconds."
  // Logs "The time to first-contentful-paint was 400.6999999284744 milliseconds."
});
```

### Getting separate paint and presentation timings

The `paintTime` and `presentationTime` properties enable you to retrieve specific timings for the paint phase starting and the painted pixels being drawn on the screen. The `paintTime` is broadly interoperable, whereas the `presentationTime` is implementation-dependent.

This example builds on the earlier [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md) example, showing how to check for `paintTime` and `presentationTime` support and retrieve those values if they are available. In non-supporting browsers, the code retrieves the `loadTime`.

```js
const entries = performance.getEntriesByType("paint");
entries.forEach((entry) => {
  if (entry.presentationTime) {
    console.log(
      "paintTime:",
      entry.paintTime,
      "presentationTime:",
      entry.presentationTime,
    );
  } else if (entry.paintTime) {
    console.log("paintTime:", entry.paintTime);
  } else {
    console.log("loadTime", entry.loadTime);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformancePaintTiming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformancePaintTiming)

## See also

- [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md)
