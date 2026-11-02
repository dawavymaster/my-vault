---
title: 'MDN — PerformanceEntry: startTime property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/startTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7cc795c18524a97d91ba3c6ff540d0c08e08088319a960a228f36a0a15abee0b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 280
---

# MDN — PerformanceEntry: startTime property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Event: timeStamp property](Web-API-Event-timeStamp--23de4a67ec.md) · [LargestContentfulPaint: renderTime property](Web-API-LargestContentfulPaint-renderTime--14cc02c2f1.md) · [Performance: mark() method](Web-API-Performance-mark--6bdae5f863.md) · [Performance: measure() method](Web-API-Performance-measure--e52eee52b7.md) · [PerformanceElementTiming: renderTime property](Web-API-PerformanceElementTiming-renderTime--0fc4ec28f8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/startTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceentry/starttime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceentry/starttime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceEntry.startTime`

## Reference text

*[worker availability: see upstream page]*

The read-only **`startTime`** property returns the first [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) recorded for this [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md). The meaning of this property depends on the value of this entry's [entryType](Web-API-PerformanceEntry-entryType--775e676772.md).

## Value

A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the first timestamp when the
[PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) was created.

The meaning of this property depends on the value of this performance entry's [entryType](Web-API-PerformanceEntry-entryType--775e676772.md):

- `element`
  - : Either the value of this entry's [renderTime](Web-API-PerformanceElementTiming-renderTime--0fc4ec28f8.md) if it is not `0`, otherwise the value of this entry's [loadTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/loadTime).
- `event`
  - : The time the event was created, i.e., the event's [`timeStamp`](Web-API-Event-timeStamp--23de4a67ec.md) property.
- `first-input`
  - : The time the first input event was created, i.e., that event's [`timeStamp`](Web-API-Event-timeStamp--23de4a67ec.md).
- `largest-contentful-paint`
  - : The value of this entry's [renderTime](Web-API-LargestContentfulPaint-renderTime--14cc02c2f1.md) if it is not `0`, otherwise the value of this entry's [loadTime](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/loadTime).
- `layout-shift`
  - : The time when the layout shift started.
- `longtask`
  - : The time when the task started.
- `mark`
  - : The time at which the mark was created by a call to [performance.mark()](Web-API-Performance-mark--6bdae5f863.md).
- `measure`
  - : The time at which the measure was created by a call to [performance.measure()](Web-API-Performance-measure--e52eee52b7.md).
- `navigation`
  - : Always `0`.
- `paint`
  - : The time when the paint occurred.
- `resource`
  - : The time the resource fetch started, including redirects. If there are no HTTP redirects or their timing information is not exposed, this value is equivalent to [PerformanceResourceTiming.fetchStart](Web-API-PerformanceResourceTiming-fetchStart--dc1d217c33.md). Otherwise, this value can be earlier than `fetchStart`.
- `taskattribution`
  - : Always `0`.
- `visibility-state`
  - : The time when the visibility state change occurred.

## Examples

### Using the startTime property

The following example shows the use of the `startTime` property which you can log during performance observation.

Note: The [performance.mark()](Web-API-Performance-mark--6bdae5f863.md) method allows you to set your own `startTime`, and the [performance.measure()](Web-API-Performance-measure--e52eee52b7.md) method allows you to set the start of the measure.

```js
performance.mark("my-mark");
performance.mark("my-other-mark", { startTime: 12.5 });

loginButton.addEventListener("click", (clickEvent) => {
  performance.measure("login-click", { start: clickEvent.timeStamp });
});

function perfObserver(list, observer) {
  list.getEntries().forEach((entry) => {
    if (entry.entryType === "mark") {
      console.log(`${entry.name}'s startTime: ${entry.startTime}`);
    }
    if (entry.entryType === "measure") {
      console.log(`${entry.name}'s duration: ${entry.duration}`);
    }
  });
}
const observer = new PerformanceObserver(perfObserver);
observer.observe({ entryTypes: ["measure", "mark"] });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/startTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEntry/startTime)
