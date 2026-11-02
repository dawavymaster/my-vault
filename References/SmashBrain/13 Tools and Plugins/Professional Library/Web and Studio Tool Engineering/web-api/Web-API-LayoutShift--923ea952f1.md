---
title: MDN — LayoutShift
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 012202708f62fded920d748dd62808e693d6b0ea27f152f9b721ead27ad6d007
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 313
upstream_status:
- experimental
---

# MDN — LayoutShift

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [LayoutShift: lastInputTime property](Web-API-LayoutShift-lastInputTime--1bacfced5d.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: name property](Web-API-PerformanceEntry-name--186f495e5e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/layoutshift/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/layoutshift/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.LayoutShift`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift)

The `LayoutShift` interface of the [Performance API](Web-API-Performance_API--59b9cc3174.md) provides insights into the layout stability of web pages based on movements of the elements on the page.

## Description

A layout shift happens when any element that is visible in the viewport changes its position between two frames. These elements are described as being **unstable**, indicating a lack of visual stability.

The Layout Instability API provides a way to measure and report on these layout shifts. All tools for debugging layout shifts, including those in the browser's developer tools, use this API. The API can also be used to observe and debug layout shifts by logging the information to the console, to send the data to a server endpoint, or to web page analytics.

Performance tools can use this API to calculate a [CLS](https://developer.mozilla.org/en-US/docs/Glossary/CLS) score.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift)

## Instance properties

This interface extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties by qualifying them as follows:

- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]* *[experimental]*
  - : Always returns `0` (the concept of duration does not apply to layout shifts).
- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]* *[experimental]*
  - : Always returns `"layout-shift"`.
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]* *[experimental]*
  - : Always returns `"layout-shift"`.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]* *[experimental]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time when the layout shift started.

This interface also supports the following properties:

- [LayoutShift.value](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift/value) *[read-only]* *[experimental]*
  - : Returns the layout shift score calculated as the impact fraction (fraction of the viewport that was shifted) multiplied by the distance fraction (distance moved as a fraction of viewport).
- [LayoutShift.hadRecentInput](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift/hadRecentInput) *[read-only]* *[experimental]*
  - : Returns `true` if [lastInputTime](Web-API-LayoutShift-lastInputTime--1bacfced5d.md) is less than 500 milliseconds in the past.
- [LayoutShift.lastInputTime](Web-API-LayoutShift-lastInputTime--1bacfced5d.md) *[read-only]* *[experimental]*
  - : Returns the time of the most recent excluding input (user input that would exclude this entry as a contributor to the CLS score) or `0` if no excluding input has occurred.
- [LayoutShift.sources](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift/sources) *[read-only]* *[experimental]*
  - : Returns an array of [LayoutShiftAttribution](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShiftAttribution) objects with information on the elements that were shifted.

## Instance methods

- [LayoutShift.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `LayoutShift` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Examples

### Logging layout shift values

The following example shows how to capture layout shifts and log them to the console.

```js
const observer = new PerformanceObserver((list) => {
  for (const entry of list.getEntries()) {
    // Count layout shifts without recent user input only
    if (!entry.hadRecentInput) {
      console.log("LayoutShift value:", entry.value);
      if (entry.sources) {
        for (const { node, currentRect, previousRect } of entry.sources)
          console.log("LayoutShift source:", node, {
            currentRect,
            previousRect,
          });
      }
    }
  }
});

observer.observe({ type: "layout-shift", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift)

## See also

- [LayoutShiftAttribution](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShiftAttribution)
- [CLS](https://developer.mozilla.org/en-US/docs/Glossary/CLS)
