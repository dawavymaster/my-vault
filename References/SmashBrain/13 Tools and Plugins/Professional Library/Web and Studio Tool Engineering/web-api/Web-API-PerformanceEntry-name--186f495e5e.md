---
title: 'MDN — PerformanceEntry: name property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/name
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9f9c9b78d37ce7d1e70fd4922ea790e9dde4b87253bd11a8680cfeff228cc9b6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 485
---

# MDN — PerformanceEntry: name property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) · [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) · [LayoutShift](Web-API-LayoutShift--923ea952f1.md) · [Performance](Web-API-Performance--756d1d4876.md) · [Performance: getEntriesByName() method](Web-API-Performance-getEntriesByName--44847edc35.md) · [Performance: mark() method](Web-API-Performance-mark--6bdae5f863.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/name) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceentry/name/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceentry/name/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceEntry.name`

## Reference text

*[worker availability: see upstream page]*

The read-only **`name`** property of the [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) interface is a string representing the name for a performance entry. It acts as an identifier, but it does not have to be unique. The value depends on the subclass.

## Value

A string. The value depends on the subclass of the `PerformanceEntry` object as shown by the table below.

<table class="no-markdown">
  <thead>
    <tr>
      <th scope="col">Subclass</th>
      <th scope="col">Value</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md)</td>
      <td>Always returns an empty string.</td>
    </tr>
    <tr>
      <td>[LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md)</td>
      <td>Always returns an empty string.</td>
    </tr>
    <tr>
      <td>[LayoutShift](Web-API-LayoutShift--923ea952f1.md)</td>
      <td>Always returns <code>"layout-shift"</code>.</td>
    </tr>
    <tr>
      <td>[PerformanceElementTiming](Web-API-PerformanceElementTiming--5bc5d899e2.md)</td>
      <td>One of the following strings:
        <ul>
          <li><code>"image-paint"</code></li>
          <li><code>"text-paint"</code></li>
        </ul>
      </td>
    </tr>
    <tr>
      <td>[PerformanceEventTiming](Web-API-PerformanceEventTiming--aaca32221b.md)</td>
      <td>The associated event's type.</td>
    </tr>
    <tr>
      <td>[PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md)</td>
      <td>Always returns <code>"long-animation-frame"</code>.</td>
    </tr>
    <tr>
      <td>[PerformanceLongTaskTiming](Web-API-PerformanceLongTaskTiming--c414724ea8.md)</td>
      <td>One of the following strings:
        <ul>
          <li><code>"cross-origin-ancestor"</code></li>
          <li><code>"cross-origin-descendant"</code></li>
          <li><code>"cross-origin-unreachable"</code></li>
          <li><code>"multiple-contexts"</code></li>
          <li><code>"same-origin-ancestor"</code></li>
          <li><code>"same-origin-descendant"</code></li>
          <li><code>"same-origin"</code></li>
          <li><code>"self"</code></li>
          <li><code>"unknown"</code></li>
        </ul>
      </td>
    </tr>
    <tr>
      <td>[PerformanceMark](Web-API-PerformanceMark--828fc97042.md)</td>
      <td>
        The name used when the mark was created by calling
        [performance.mark()](Web-API-Performance-mark--6bdae5f863.md).
      </td>
    </tr>
    <tr>
      <td>[PerformanceMeasure](Web-API-PerformanceMeasure--d751cd1ed6.md)</td>
      <td>
        The name used when the measure was created by calling
        [performance.measure()](Web-API-Performance-measure--e52eee52b7.md).
      </td>
    </tr>
    <tr>
      <td>[PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md)</td>
      <td>The resolved URL of the requested resource.
      Note that this omits any <a href="../web-uri/Web-URI-Reference-Fragment-Text_fragments--ca49874335.md">text fragments</a> or other fragment directives.
      The value doesn't change even if the request is redirected.
      </td>
    </tr>
    <tr>
      <td>[PerformancePaintTiming](Web-API-PerformancePaintTiming--6e97975a0e.md)</td>
      <td>One of the following strings:
        <ul>
          <li><code>"first-paint"</code></li>
          <li><code>"first-contentful-paint"</code></li>
        </ul>
      </td>
    </tr>
    <tr>
      <td>[PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md)</td>
      <td>The resolved URL of the requested resource. This value doesn't change even if the request is redirected.</td>
    </tr>
    <tr>
      <td>[PerformanceSoftNavigation](Web-API-PerformanceSoftNavigation--5894b4f55d.md)</td>
      <td>The new URL navigated to.</td>
    </tr>
    <tr>
      <td>[TaskAttributionTiming](Web-API-TaskAttributionTiming--8642189c86.md)</td>
      <td>Always returns <code>"unknown"</code>.</td>
    </tr>
    <tr>
      <td>[VisibilityStateEntry](Web-API-VisibilityStateEntry--b0c98b9bea.md)</td>
      <td>One of the following strings:
        <ul>
          <li><code>"visible"</code></li>
          <li><code>"hidden"</code></li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

## Examples

### Filtering performance entries by name

When the `PerformanceEntry` is a [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) object, the `name` property refers to the resolved URL of the requested resource.
In this case, the `name` property can be useful to filter out specific resources, for example all SVG images.

```js
// Log durations of SVG resources
performance.getEntriesByType("resource").forEach((entry) => {
  if (entry.name.endsWith(".svg")) {
    console.log(`${entry.name}'s duration: ${entry.duration}`);
  }
});
```

### Getting performance entries by name

Both [Performance](Web-API-Performance--756d1d4876.md) and [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) provide methods that allow you to get performance entries by name directly. You don't necessarily need the `name` property for that, instead you might use [Performance.getEntriesByName()](Web-API-Performance-getEntriesByName--44847edc35.md) or [PerformanceObserverEntryList.getEntriesByName()](Web-API-PerformanceObserverEntryList-getEntriesByName--be8c852aba.md).

```js
// Log all marks named "debug-marks" at this point in time
const debugMarks = performance.getEntriesByName("debug-mark", "mark");
debugMarks.forEach((entry) => {
  console.log(`${entry.name}'s startTime: ${entry.startTime}`);
});

// PerformanceObserver version
// Log all marks named "debug-marks" when they happen
function perfObserver(list, observer) {
  list.getEntriesByName("debug-mark", "mark").forEach((entry) => {
    console.log(`${entry.name}'s startTime: ${entry.startTime}`);
  });
}
const observer = new PerformanceObserver(perfObserver);
observer.observe({ entryTypes: ["measure", "mark"] });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/name)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/name)

## See also

- [Performance.getEntriesByName()](Web-API-Performance-getEntriesByName--44847edc35.md)
- [PerformanceObserverEntryList.getEntriesByName()](Web-API-PerformanceObserverEntryList-getEntriesByName--be8c852aba.md)
