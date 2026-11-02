---
title: 'MDN — PerformanceEntry: duration property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/duration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fe8d46231313df220412cb9fd0cacd1c77e9f1ab4b52adeafbf9805305420cd9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — PerformanceEntry: duration property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: startTime property](Web-API-PerformanceEntry-startTime--6d350bb58f.md) · [PerformanceNavigationTiming: loadEventEnd property](Web-API-PerformanceNavigationTiming-loadEventEnd--759665bc0d.md) · [PerformanceResourceTiming: responseEnd property](Web-API-PerformanceResourceTiming-responseEnd--65444a6ae0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/duration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceentry/duration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceentry/duration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceEntry.duration`

## Reference text

*[worker availability: see upstream page]*

The read-only **`duration`** property returns a [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) that is the duration of the [performance entry](Web-API-PerformanceEntry--eb97e43d79.md). The meaning of this property depends on the value of this entry's [entryType](Web-API-PerformanceEntry-entryType--775e676772.md).

## Value

A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the duration of the [performance entry](Web-API-PerformanceEntry--eb97e43d79.md). If the duration concept doesn't apply for a particular performance metric, a duration of `0` is returned.

The meaning of this property depends on the value of this performance entry's [entryType](Web-API-PerformanceEntry-entryType--775e676772.md):

- `event`
  - : The time from the event's `startTime` to the next rendering paint (rounded to the nearest 8ms).
- `first-input`
  - : The time from the first input event's `startTime` to the next rendering paint (rounded to the nearest 8ms).
- `longtask`
  - : The elapsed time between the start and end of task, with a 1ms granularity.
- `measure`
  - : The duration of the measure.
- `navigation`
  - : The difference between the entry's [loadEventEnd](Web-API-PerformanceNavigationTiming-loadEventEnd--759665bc0d.md) and [startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) properties.
- `resource`
  - : The entry's [responseEnd](Web-API-PerformanceResourceTiming-responseEnd--65444a6ae0.md) value minus the entry's [startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) value.

For the following entry types, `duration` is not applicable, and in this case the value is always `0`:

- `element`
- `largest-contentful-paint`
- `layout-shift`
- `mark`
- `paint`
- `taskattribution`
- `visibility-state`

## Examples

### Using the duration property

The following example logs all observed performance entries with a `duration` larger than `0`.

```js
function perfObserver(list, observer) {
  list.getEntries().forEach((entry) => {
    if (entry.duration > 0) {
      console.log(`${entry.name}'s duration: ${entry.duration}`);
    }
  });
}
const observer = new PerformanceObserver(perfObserver);
observer.observe({ entryTypes: ["measure", "mark", "resource"] });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/duration)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/duration)
