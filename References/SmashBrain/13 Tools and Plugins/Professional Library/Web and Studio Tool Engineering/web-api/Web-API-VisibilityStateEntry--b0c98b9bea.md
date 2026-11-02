---
title: MDN — VisibilityStateEntry
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VisibilityStateEntry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0b1ea1361dfcdc3fbb992090592e67c28be731f68e48ec0449fa47591fc78737
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 252
upstream_status:
- experimental
---

# MDN — VisibilityStateEntry

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Page Visibility API](Web-API-Page_Visibility_API--f315add42b.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: name property](Web-API-PerformanceEntry-name--186f495e5e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VisibilityStateEntry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/visibilitystateentry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/visibilitystateentry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.VisibilityStateEntry`

## Reference text

[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/API/VisibilityStateEntry)

The **`VisibilityStateEntry`** interface provides timings of page visibility state changes, i.e., when a tab changes from the foreground to the background or vice versa.

This can be used to pinpoint visibility changes on the performance timeline, and cross-reference them against other performance entries such as "first-contentful-paint" (see [PerformancePaintTiming](Web-API-PerformancePaintTiming--6e97975a0e.md)).

There are two key visibility state change times that this API reports on:

- `visible`: The time when the page becomes visible (i.e., when its tab moves into the foreground).
- `hidden`: The time when the pages become hidden (i.e., when its tab moves into the background).

The performance timeline will always have a `"visibility-state"` entry with a `startTime` of `0` and a `name` representing the initial page visibility state.

> [!NOTE]
> Like other Performance APIs, this API extends [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VisibilityStateEntry)

## Instance properties

This interface has no properties but it extends the properties of [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) by qualifying and constraining them as follows:

- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]* *[experimental]*
  - : Returns `"visibility-state"`.
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]* *[experimental]*
  - : Returns either `"visible"` or `"hidden"`.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]* *[experimental]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when the visibility state change occurred.
- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]* *[experimental]*
  - : Returns 0.

## Instance methods

This interface has no methods.

## Examples

### Basic usage

The following function could be used to log a table of all `"visibility-state"` performance entries to the console:

```js
function getVisibilityStateEntries() {
  const visibilityStateEntries =
    performance.getEntriesByType("visibility-state");
  console.table(visibilityStateEntries);
}
```

### Correlating visibility state changes with paint timing

The below function gets a reference to all `"visibility-state"` entries and the `"first-contentful-paint"` entry, then uses [Array.some()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-some--cd5079cc53.md) to test whether any of the `"hidden"` visibility entries occurred before the first contentful paint:

```js
function wasHiddenBeforeFirstContentfulPaint() {
  const fcpEntry = performance.getEntriesByName("first-contentful-paint")[0];
  const visibilityStateEntries =
    performance.getEntriesByType("visibility-state");
  return visibilityStateEntries.some(
    (e) => e.startTime < fcpEntry.startTime && e.name === "hidden",
  );
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VisibilityStateEntry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VisibilityStateEntry)

## See also

[Page Visibility API](Web-API-Page_Visibility_API--f315add42b.md)
