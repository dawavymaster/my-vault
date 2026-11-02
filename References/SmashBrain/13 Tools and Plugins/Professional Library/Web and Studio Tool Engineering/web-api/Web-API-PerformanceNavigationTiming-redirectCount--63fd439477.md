---
title: 'MDN — PerformanceNavigationTiming: redirectCount property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/redirectCount
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b338e0d3a8721e754cc9fa54acc63029c2ef21457a7df3e2f5a153b06cffea92
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 215
---

# MDN — PerformanceNavigationTiming: redirectCount property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [PerformanceResourceTiming: redirectEnd property](Web-API-PerformanceResourceTiming-redirectEnd--714fa75339.md) · [PerformanceResourceTiming: redirectStart property](Web-API-PerformanceResourceTiming-redirectStart--ee120f09af.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/redirectCount) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancenavigationtiming/redirectcount/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancenavigationtiming/redirectcount/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceNavigationTiming.redirectCount`

## Reference text

The **`redirectCount`** read-only property returns a number representing the number of redirects since the last non-redirect navigation in the current browsing context.

The higher the number of redirects on a page, the longer the page load time. To improve the performance of your web page, avoid multiple redirects.

The [redirectStart](Web-API-PerformanceResourceTiming-redirectStart--ee120f09af.md) and [redirectEnd](Web-API-PerformanceResourceTiming-redirectEnd--714fa75339.md) properties can be used to measure redirection time. Note that they will return `0` for cross-origin redirects.

Note that client-side redirects, such as `<meta http-equiv="refresh" content="0; url=https://example.com/">` are not considered here.

## Value

The `redirectCount` property can have the following values:

- A number representing the number of redirects since the last non-redirect navigation in the current browsing context.
- `0` if the redirect is cross-origin.

## Examples

### Logging entries with redirects

The `redirectCount` property can be used to check whether there are one or more redirects. We log the entry's name and the redirection time if it is available.

Example using a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), which notifies of new `navigation` performance entries as they are recorded in the browser's performance timeline. Use the `buffered` option to access entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    const name = entry.name;
    const redirectCount = entry.redirectCount;
    const redirectTime = entry.redirectEnd - entry.redirectStart;
    if (redirectCount > 0) {
      console.log(`${name}: Redirect count: ${redirectCount}`);
      if (redirectTime > 0) {
        console.log(`${name}: Redirect time: ${redirectTime}ms`);
      }
    }
  });
});

observer.observe({ type: "navigation", buffered: true });
```

Example using [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md), which only shows `navigation` performance entries present in the browser's performance timeline at the time you call this method:

```js
const entries = performance.getEntriesByType("navigation");
entries.forEach((entry) => {
  const name = entry.name;
  const redirectCount = entry.redirectCount;
  const redirectTime = entry.redirectEnd - entry.redirectStart;
  if (redirectCount > 0) {
    console.log(`${name}: Redirect count: ${redirectCount}`);
    if (redirectTime > 0) {
      console.log(`${name}: Redirect time: ${redirectTime}ms`);
    }
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/redirectCount)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/redirectCount)

## See also

- [PerformanceResourceTiming.redirectStart](Web-API-PerformanceResourceTiming-redirectStart--ee120f09af.md)
- [PerformanceResourceTiming.redirectEnd](Web-API-PerformanceResourceTiming-redirectEnd--714fa75339.md)
