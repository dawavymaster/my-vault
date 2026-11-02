---
title: 'MDN — PerformanceObserver: observe() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/observe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b97bf83292d5a3dc14b99623d27814e0b12baacf2a5e89cf5a71ab78ba978893
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 303
---

# MDN — PerformanceObserver: observe() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEventTiming](Web-API-PerformanceEventTiming--aaca32221b.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/observe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceobserver/observe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceobserver/observe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PerformanceObserver.observe`

## Reference text

*[worker availability: see upstream page]*

The **`observe()`** method of the **[PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md)** interface is used to specify the set of performance entry types to observe.

See [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) for a list of entry types and [PerformanceObserver.supportedEntryTypes](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/supportedEntryTypes_static) for a list of entry types the user agent supports.

When a matching performance entry is recorded, the performance observer's callback function—set when creating the [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md)—is invoked.

## Syntax

```js-nolint
observe(options)
```

### Parameters

- `options`
  - : An object with the following possible members:
    - `buffered`
      - : A boolean flag to indicate whether buffered entries should be queued into the observer's buffer. Must be used only with the `type` option.
    - `durationThreshold`
      - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) defining the threshold for [PerformanceEventTiming](Web-API-PerformanceEventTiming--aaca32221b.md) entries. Defaults to 104ms and is rounded to the nearest of 8ms. Lowest possible threshold is 16ms. May not be used together with the `entryTypes` option.
    - `entryTypes`
      - : An array of strings, each specifying one performance entry type to observe. May not be used together with
        the `type`, `buffered`, or `durationThreshold` options.

        See [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) for a list of valid performance entry type names. Unrecognized types are ignored, though the browser may output a warning message to the console to help developers debug their code. If no valid types are found, `observe()` has no effect.

    - `type`
      - : A single string specifying exactly one performance entry type to observe. May not be used together with the `entryTypes` option.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

### Watching multiple performance entry types

This example creates a `PerformanceObserver` and watches for `"mark"` and `"measure"` entry types as specified by the `entryTypes` option given in the `observe()` method.

```js
const observer = new PerformanceObserver((list, obj) => {
  list.getEntries().forEach((entry) => {
    // Process "mark" and "measure" events
  });
});
observer.observe({ entryTypes: ["mark", "measure"] });
```

### Watching a single performance entry type

The following example retrieves buffered events and subscribes to newer events for resource timing events ([PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md)) using the `buffered` and `type` configuration options. Whenever you need to configure the observer to use the `buffered` or `durationThreshold` option, use `type` instead of `entryType`. Collecting multiple types of performance entry types will not work otherwise.

```js
const observer = new PerformanceObserver((list, obj) => {
  list.getEntries().forEach((entry) => {
    // Process "resource" events
  });
});
observer.observe({ type: "resource", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/observe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver/observe)
