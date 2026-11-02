---
title: 'MDN — LargestContentfulPaint: renderTime property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/renderTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b0726a291be8f51fee58712020a347fe0cef63d13dd2817c753b10f165a005f2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 237
---

# MDN — LargestContentfulPaint: renderTime property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) · [PerformanceEntry: startTime property](Web-API-PerformanceEntry-startTime--6d350bb58f.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/renderTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/largestcontentfulpaint/rendertime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/largestcontentfulpaint/rendertime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.LargestContentfulPaint.renderTime`

## Reference text

The **`renderTime`** read-only property of the [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) interface represents the time that the element was rendered to the screen.

## Value

The `renderTime` property can have the following values:

- A [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time in milliseconds that the element was rendered to the screen.
- `0` or a coarsened [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) if the resource is a cross-origin request and no [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) HTTP response header is used.

### Cross-origin image render time

For security reasons, the value of the `renderTime` property was originally `0` if the resource is a cross-origin request.

Browsers [may now expose a slightly coarsened render time](https://github.com/w3c/paint-timing/issues/104) in these situations. Check for [browser support](#browser_compatibility).

To expose more accurate cross-origin render-time information, the [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) HTTP response header needs to be set.

For example, to allow `https://developer.mozilla.org` to see an accurate `renderTime`, the cross-origin resource should send:

```http
Timing-Allow-Origin: https://developer.mozilla.org
```

### Use `startTime` over `renderTime`

Regardless of the accuracy of the `renderTime`, developers should use [startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) over `renderTime` as the LCP time. This returns the value of the entry's `renderTime` if it is not `0`, and otherwise the value of this entry's [loadTime](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/loadTime) so removes the need to check for 0 values for non-supporting browsers.

## Examples

### Logging the renderTime of the largest contentful paint

This example uses a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) notifying of new `largest-contentful-paint` performance entries as they are recorded in the browser's performance timeline. The `buffered` option is used to access entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  const entries = list.getEntries();
  const lastEntry = entries[entries.length - 1]; // Use the latest LCP candidate
  console.log(lastEntry.renderTime);
});
observer.observe({ type: "largest-contentful-paint", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/renderTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/renderTime)
