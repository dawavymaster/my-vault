---
title: 'MDN — PerformanceEntry: entryType property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/entryType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d338fc1c1ddf7157a366f7a070bd78b9ef8f1b26c669f9a0af3d42d9f675db2a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 447
---

# MDN — PerformanceEntry: entryType property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) · [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) · [LayoutShift](Web-API-LayoutShift--923ea952f1.md) · [Performance](Web-API-Performance--756d1d4876.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceElementTiming](Web-API-PerformanceElementTiming--5bc5d899e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/entryType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceentry/entrytype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceentry/entrytype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceEntry.entryType`

## Reference text

*[worker availability: see upstream page]*

The read-only **`entryType`** property returns a string representing the type of performance metric that this entry represents.

All supported `entryTypes` are available using the static property [PerformanceObserver.supportedEntryTypes](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/supportedEntryTypes_static).

## Value

A string. The return value depends on the subtype of the `PerformanceEntry` object. Some subtypes have more than one `entryType`.

- `element`
  - : Reports load time of elements.

    The entry instance will be a [PerformanceElementTiming](Web-API-PerformanceElementTiming--5bc5d899e2.md) object.

- `event`
  - : Reports event latencies.

    The entry instance will be a [PerformanceEventTiming](Web-API-PerformanceEventTiming--aaca32221b.md) object.

- `first-input`
  - : Reports the [First Input Delay](https://developer.mozilla.org/en-US/docs/Glossary/First%20Input%20Delay) (FID).

    The entry instance will be a [PerformanceEventTiming](Web-API-PerformanceEventTiming--aaca32221b.md) object.

- `interaction-contentful-paint`
  - : Reports the largest paint an element triggered on screen after an interaction.

    The entry instance will be a [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) object.

- `largest-contentful-paint`
  - : Reports the largest paint an element triggered on screen.

    The entry instance will be a [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) object.

- `layout-shift`
  - : Reports layout stability of web pages based on movements of the elements on the page.

    The entry instance will be a [LayoutShift](Web-API-LayoutShift--923ea952f1.md) object.

- `long-animation-frame`
  - : Reports instances of [long animation frames (LoAFs)](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md).

    The entry instance will be a [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md) object.

- `longtask`
  - : Reports instances of long tasks.

    The entry instance will be a [PerformanceLongTaskTiming](Web-API-PerformanceLongTaskTiming--c414724ea8.md) object.

- `mark`
  - : Reports your own custom performance markers.

    The entry instance will be a [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) object.

- `measure`
  - : Reports your own custom performance measures.

    The entry instance will be a [PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md) object.

- `navigation`
  - : Reports document navigation timing.

    The entry instance will be a [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) object.

- `paint`
  - : Reports key moments of document rendering (first paint, first contentful paint) during page load.

    The entry instance will be a [PerformancePaintTiming](Web-API-PerformancePaintTiming--6e97975a0e.md) object.

- `resource`
  - : Reports timing information for resources in a document.

    The entry instance will be a [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) object.

- `soft-navigation`
  - : Reports the paints triggered on screen after a user interaction and a URL update triggered a [soft navigation](https://developer.mozilla.org/en-US/docs/Glossary/soft%20navigation).

    The entry instance will be a [PerformanceSoftNavigation](Web-API-PerformanceSoftNavigation--5894b4f55d.md) object.

- `taskattribution`
  - : Reports the type of work that contributed significantly to the long task.

    The entry instance will be a [TaskAttributionTiming](Web-API-TaskAttributionTiming--8642189c86.md) object.

- `visibility-state`
  - : Reports the timing of page visibility state changes, i.e., when a tab changes from the foreground to the background or vice versa.

    The entry instance will be a [VisibilityStateEntry](Web-API-VisibilityStateEntry--b0c98b9bea.md) object.

## Examples

### Filtering performance entries by type

The `entryType` property can be useful when filtering out specific performance entries. For example, you might want to check all script resources, so you would check for an `entryType` of `"resource"` and an [initiatorType](Web-API-PerformanceResourceTiming-initiatorType--5736a040e7.md) of `"script"`.

```js
const scriptResources = performance
  .getEntries()
  .filter(
    (entry) =>
      entry.entryType === "resource" && entry.initiatorType === "script",
  );
console.log(scriptResources);
```

### Getting performance entries by type

Both, [Performance](Web-API-Performance--756d1d4876.md) and [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), provide methods that allow you to get performance entries by type directly. You don't necessarily need the `entryType` property for that, instead you might use [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md) or [PerformanceObserverEntryList.getEntriesByType()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserverEntryList/getEntriesByType).

Also, when observing with a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), the [observe()](Web-API-PerformanceObserver-observe--df92b05195.md) method takes an array of `entryTypes` in its options object where you can decide which entry types to observe.

```js
// Log all resource entries at this point
const resources = performance.getEntriesByType("resource");
resources.forEach((entry) => {
  console.log(`${entry.name}'s duration: ${entry.duration}`);
});

// PerformanceObserver version
// Log all resource entries when they are available
function perfObserver(list, observer) {
  list.getEntriesByType("resource").forEach((entry) => {
    console.log(`${entry.name}'s duration: ${entry.duration}`);
  });
}
const observer = new PerformanceObserver(perfObserver);
observer.observe({ entryTypes: ["resource", "navigation"] });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/entryType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/entryType)

## See also

- [PerformanceObserver.supportedEntryTypes](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/supportedEntryTypes_static)
- [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md)
- [PerformanceObserverEntryList.getEntriesByType()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserverEntryList/getEntriesByType)
