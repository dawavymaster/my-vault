---
title: 'MDN — PerformanceEntry: navigationId property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/navigationId
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d581281eaff3017ea1c0e95ce2cd9fcaac346b2587094abf8c13aac89df4d1bd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 228
upstream_status:
- experimental
---

# MDN — PerformanceEntry: navigationId property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [PerformanceSoftNavigation](Web-API-PerformanceSoftNavigation--5894b4f55d.md) · [PerformanceSoftNavigation: getLargestInteractionContentfulPaint() method](Web-API-PerformanceSoftNavigation-getLargestInteractionContentful--a4b19b706b.md) · [Performance APIs](Web-API-Performance_API--59b9cc3174.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/navigationId) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceentry/navigationid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceentry/navigationid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceEntry.navigationId`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/navigationId)

The **`navigationId`** read-only property of the [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) interface returns the ID of the navigation that this paint happened under.

## Value

An integer that can be matched to a corresponding [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) or [PerformanceSoftNavigation](Web-API-PerformanceSoftNavigation--5894b4f55d.md) entry.

## Description

Using [PerformanceSoftNavigation](Web-API-PerformanceSoftNavigation--5894b4f55d.md) entries, you can measure when [Soft Navigations](https://developer.mozilla.org/en-US/docs/Glossary/Soft%20Navigation) happened without hooking into the code that made the soft navigation.

This enables slicing the performance timeline used by the [performance APIs](Web-API-Performance_API--59b9cc3174.md) to attribute performance measures to the navigation they occurred under. As performance entries are emitted after the fact and may be delayed, they may relate to previous navigations; you cannot assume they relate to the current URL. The `navigationId` indicates which navigation the entry happened under.

### `navigationId` and measuring soft navigation Largest Contentful Paints

During [Soft Navigations](https://developer.mozilla.org/en-US/docs/Glossary/Soft%20Navigation), paints that happen before the URL is updated will have a `navigationId` that references the location being _navigated from_. When measuring the [Largest Contentful Paint (LCP)](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20Contentful%20Paint) of an in-flight soft navigation, you will likely want to associate it with the location being _navigated to_. For the LCP case, [PerformanceSoftNavigation.getLargestInteractionContentfulPaint()](Web-API-PerformanceSoftNavigation-getLargestInteractionContentful--a4b19b706b.md) and [InteractionContentfulPaint.interactionId](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint/interactionId) are more effective at considering all relevant paints regardless of the `navigationId` when calculating that metric.

## Examples

### Logging the `navigationId` of the soft navigation

This example uses a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) to log new `soft-navigation` performance entries as they are recorded in the browser's performance timeline. The `buffered` option is used to access entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  for (const entry of list.getEntries()) {
    console.log("Soft Nav:", entry.startTime, entry.navigationId);
  }
});
observer.observe({ type: "soft-navigation", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/navigationId)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/navigationId)
