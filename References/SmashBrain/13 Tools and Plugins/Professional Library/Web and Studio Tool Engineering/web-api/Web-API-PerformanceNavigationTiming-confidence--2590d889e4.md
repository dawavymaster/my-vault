---
title: 'MDN — PerformanceNavigationTiming: confidence property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/confidence
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c4340d20b8886af3c5d7e2a8f25469620d11eb55e05dbe58fb191b3550c2cb03
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
upstream_status:
- experimental
---

# MDN — PerformanceNavigationTiming: confidence property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [PerformanceTimingConfidence](Web-API-PerformanceTimingConfidence--c825f31591.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/confidence) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancenavigationtiming/confidence/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancenavigationtiming/confidence/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceNavigationTiming.confidence`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/confidence)

The **`confidence`** read-only property of the [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) interface returns a [PerformanceTimingConfidence](Web-API-PerformanceTimingConfidence--c825f31591.md) object containing information that indicates whether a performance record reflects typical application performance, or is likely affected by external factors.

For example, if a website has loaded after a browser "cold start" or session restore, its pages may load more slowly as a result. In such cases, a `low` confidence [value](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/value) would be returned for an associated performance record. On the other hand, if the browser determines a returned performance record to be representative of typical application performance, a `high` confidence value is returned.

This confidence measure is useful for developers when trying to determine whether a performance issue is a legitimate concern, or an outlier being caused by external factors.

## Value

A [PerformanceTimingConfidence](Web-API-PerformanceTimingConfidence--c825f31591.md) object.

## Examples

### Basic usage

This example uses a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) to retrieve confidence data from observed [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) entries. The [value](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/value) property is an enumerated value of `low` or `high`, indicating a broad confidence measure, whereas the [randomizedTriggerRate](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTimingConfidence/randomizedTriggerRate) property is a number inside the interval `0` to `1` inclusive, representing a percentage value that indicates how often noise is applied when exposing the `value`.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    console.log(
      `${entry.name} confidence: ${entry.confidence.value}`,
      `Trigger rate: ${entry.confidence.randomizedTriggerRate}`,
    );
  });
});

observer.observe({ type: "navigation", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/confidence)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/confidence)

## See also

- [PerformanceTimingConfidence](Web-API-PerformanceTimingConfidence--c825f31591.md)
