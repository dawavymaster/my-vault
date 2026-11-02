---
title: 'MDN — Performance: getEntriesByType() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Performance/getEntriesByType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5be8294a2325e0c9ede79c0499d7346a472f2f7db2762234f1453be98e2c082b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — Performance: getEntriesByType() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) · [LayoutShift](Web-API-LayoutShift--923ea952f1.md) · [Performance: getEntries() method](Web-API-Performance-getEntries--2d7171829b.md) · [Performance: getEntriesByName() method](Web-API-Performance-getEntriesByName--44847edc35.md) · [PerformanceElementTiming](Web-API-PerformanceElementTiming--5bc5d899e2.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Performance/getEntriesByType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance/getentriesbytype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance/getentriesbytype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Performance.getEntriesByType`

## Reference text

*[worker availability: see upstream page]*

The **`getEntriesByType()`** method returns an array of [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) objects currently present in the performance timeline for a given _type_.

If you are interested in performance entries of certain name, see [getEntriesByName()](Web-API-Performance-getEntriesByName--44847edc35.md). For all performance entries, see [getEntries()](Web-API-Performance-getEntries--2d7171829b.md).

> [!NOTE]
> This method does not notify you about new performance entries; you will only get entries that are present in the performance timeline at the time you call this method.
> To receive notifications about entries as they become available, use a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md).

The following entry types are not supported by this method at all and won't be returned even if entries for these types might exist:

- `"element"` ([PerformanceElementTiming](Web-API-PerformanceElementTiming--5bc5d899e2.md))
- `"event"` ([PerformanceEventTiming](Web-API-PerformanceEventTiming--aaca32221b.md))
- `"largest-contentful-paint"` ([LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md))
- `"layout-shift"` ([LayoutShift](Web-API-LayoutShift--923ea952f1.md))
- `"longtask"` ([PerformanceLongTaskTiming](Web-API-PerformanceLongTaskTiming--c414724ea8.md))

To access entries of these types, you must use a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) instead.

## Syntax

```js-nolint
getEntriesByType(type)
```

### Parameters

- `type`
  - : The type of entry to retrieve such as `"mark"`. The valid entry types are listed in [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md). The supported `entryTypes` can be retrieved using the static property [PerformanceObserver.supportedEntryTypes](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/supportedEntryTypes_static).

### Return value

An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) objects that have the specified `type`. The items will be in chronological order based on the entries' [startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md). If no objects have the specified `type`, or no argument is provided, an empty array is returned.

## Examples

### Logging resource entries

The following example logs all entries with the type `"resource"`.

```js
const resources = performance.getEntriesByType("resource");
resources.forEach((entry) => {
  console.log(`${entry.name}'s startTime: ${entry.startTime}`);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance/getEntriesByType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance/getEntriesByType)

## See also

- [Performance.getEntries()](Web-API-Performance-getEntries--2d7171829b.md)
- [Performance.getEntriesByName()](Web-API-Performance-getEntriesByName--44847edc35.md)
- [PerformanceObserver.supportedEntryTypes](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/supportedEntryTypes_static)
