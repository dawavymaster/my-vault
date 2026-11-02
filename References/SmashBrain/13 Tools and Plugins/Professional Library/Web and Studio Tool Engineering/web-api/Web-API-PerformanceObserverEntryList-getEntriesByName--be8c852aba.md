---
title: 'MDN — PerformanceObserverEntryList: getEntriesByName() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserverEntryList/getEntriesByName
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b85497076c6926c43c2c0d15e29c14ac891ce624d3f6d03e046dfb86dc2a9b87
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — PerformanceObserverEntryList: getEntriesByName() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: name property](Web-API-PerformanceEntry-name--186f495e5e.md) · [PerformanceEntry: startTime property](Web-API-PerformanceEntry-startTime--6d350bb58f.md) · [PerformanceObserver: observe() method](Web-API-PerformanceObserver-observe--df92b05195.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserverEntryList/getEntriesByName) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceobserverentrylist/getentriesbyname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceobserverentrylist/getentriesbyname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PerformanceObserverEntryList.getEntriesByName`

## Reference text

*[worker availability: see upstream page]*

The **`getEntriesByName()`** method of the [PerformanceObserverEntryList](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserverEntryList) interface returns a list of explicitly observed [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) objects for a given [name](Web-API-PerformanceEntry-name--186f495e5e.md) and [entryType](Web-API-PerformanceEntry-entryType--775e676772.md). The list's members are determined by the set of [entry types](Web-API-PerformanceEntry-entryType--775e676772.md) specified in the call to the [observe()](Web-API-PerformanceObserver-observe--df92b05195.md) method. The list is available in the observer's callback function (as the first parameter in the callback).

## Syntax

```js-nolint
getEntriesByName(name)
getEntriesByName(name, type)
```

### Parameters

- `name`
  - : A string representing the name of the entry to retrieve.
- `type` *[optional]*
  - : A string representing the type of entry to retrieve such as `"mark"`. The valid entry types are listed in [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md).

### Return value

A list of explicitly _observed_ [performance entry](Web-API-PerformanceEntry--eb97e43d79.md) objects that have the specified `name` and `type`. If the `type` argument is not specified, only the `name` will be used to determine the entries to return. The items will be in chronological order based on the entries' [startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md). If no objects meet the specified criteria, an empty list is returned.

## Examples

### Working with getEntries, getEntriesByName and getEntriesByType

The following example shows the difference between the [getEntries()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserverEntryList/getEntries), `getEntriesByName()`, and [getEntriesByType()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserverEntryList/getEntriesByType) methods.

```js
const observer = new PerformanceObserver((list, obs) => {
  // Log all entries
  let perfEntries = list.getEntries();
  perfEntries.forEach((entry) => {
    console.log(`${entry.name}'s duration: ${entry.duration}`);
  });

  // Log entries named "debugging" with type "measure"
  perfEntries = list.getEntriesByName("debugging", "measure");
  perfEntries.forEach((entry) => {
    console.log(`${entry.name}'s duration: ${entry.duration}`);
  });

  // Log entries with type "mark"
  perfEntries = list.getEntriesByType("mark");
  perfEntries.forEach((entry) => {
    console.log(`${entry.name}'s startTime: ${entry.startTime}`);
  });
});

// Subscribe to various performance event types
observer.observe({
  entryTypes: ["mark", "measure", "navigation", "resource"],
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserverEntryList/getEntriesByName)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserverEntryList/getEntriesByName)
