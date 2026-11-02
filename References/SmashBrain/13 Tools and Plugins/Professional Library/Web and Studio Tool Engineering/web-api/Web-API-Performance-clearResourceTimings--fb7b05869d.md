---
title: 'MDN — Performance: clearResourceTimings() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Performance/clearResourceTimings
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ecfc09c7fbb0d463af7032610f66817292fe8baf95ab838d7e3d6804d94d2c88
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — Performance: clearResourceTimings() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Performance/clearResourceTimings) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance/clearresourcetimings/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance/clearresourcetimings/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Performance.clearResourceTimings`

## Reference text

*[worker availability: see upstream page]*

The **`clearResourceTimings()`** method removes all performance entries with an [entryType](Web-API-PerformanceEntry-entryType--775e676772.md) of `"resource"` from the browser's performance timeline and sets the size of the performance resource data buffer to zero.

To set the size of the browser's performance resource data buffer, use the
[Performance.setResourceTimingBufferSize()](https://developer.mozilla.org/en-US/docs/Web/API/Performance/setResourceTimingBufferSize) method.

To get notified when the browser's resource timing buffer is full, listen for the [resourcetimingbufferfull](https://developer.mozilla.org/en-US/docs/Web/API/Performance/resourcetimingbufferfull_event) event.

## Syntax

```js-nolint
clearResourceTimings()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

### Clearing the performance resource data buffer

To remove all resource performance entries from the buffer, call the `clearResourceTimings()` at an appropriate point in your code or paste it into the console.

```js
performance.clearResourceTimings();
performance.getEntriesByType("resource").length; // 0
```

### Taking records and emptying performance observers

When using [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) objects (especially with the `buffered` flag set to `true`), the performance resource buffer might get full quickly. However, instead of clearing the buffer, you can also store the current list of performance entries and empty the performance observer using the [PerformanceObserver.takeRecords()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/takeRecords) method. This works with all kinds of performance entry types, not just `"resource"` entries.

```js
function perfObserver(list, observer) {
  list.getEntries().forEach((entry) => {
    // do something with the entries
  });
}
const observer = new PerformanceObserver(perfObserver);
observer.observe({ type: "resource", buffered: true });

// Store entries and empty performance observer
const records = observer.takeRecords();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance/clearResourceTimings)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance/clearResourceTimings)

## See also

- [Performance.setResourceTimingBufferSize()](https://developer.mozilla.org/en-US/docs/Web/API/Performance/setResourceTimingBufferSize)
- [resourcetimingbufferfull](https://developer.mozilla.org/en-US/docs/Web/API/Performance/resourcetimingbufferfull_event)
