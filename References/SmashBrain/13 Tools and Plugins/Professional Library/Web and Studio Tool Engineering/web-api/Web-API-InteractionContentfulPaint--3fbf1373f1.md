---
title: MDN — InteractionContentfulPaint
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd19d8757b9e96d385ea1a78bc42bfc35ed2c9bc0ee7cf849f7f87bfeb492be4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 531
upstream_status:
- experimental
---

# MDN — InteractionContentfulPaint

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [InteractionContentfulPaint: largestContentfulPaint property](Web-API-InteractionContentfulPaint-largestContentfulPaint--23993f1f2d.md) · [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/interactioncontentfulpaint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/interactioncontentfulpaint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.InteractionContentfulPaint`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint)

The `InteractionContentfulPaint` interface provides timing information about [contentful paints](https://developer.mozilla.org/en-US/docs/Glossary/Contentful%20paint) attributable to an interaction.

## Instance properties

This interface directly defines the following properties:

- [InteractionContentfulPaint.interactionId](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint/interactionId) *[read-only]* *[experimental]*
  - : The id of the interaction that resulted in the paint.
- [InteractionContentfulPaint.largestContentfulPaint](Web-API-InteractionContentfulPaint-largestContentfulPaint--23993f1f2d.md) *[read-only]* *[experimental]*
  - : Returns details of the largest [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) for the interaction. This can remain the same between two `InteractionContentfulPaint` entries for the same interaction if a new contentful paint is smaller than the current largest contentful paint for that interaction.
- [InteractionContentfulPaint.paintTime](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint/paintTime) *[read-only]* *[experimental]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) of when the first rendering phase ended and the paint phase started.
- [InteractionContentfulPaint.presentationTime](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint/presentationTime) *[read-only]* *[experimental]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) of when the first painted pixels were actually drawn on the screen.

It also extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties, qualifying and constraining them as described:

- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]* *[experimental]*
  - : Returns `"interaction-contentful-paint"`.
- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]* *[experimental]*
  - : Returns the result of [InteractionContentfulPaint.presentationTime](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint/presentationTime) - [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md).
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]* *[experimental]*
  - : Always returns an empty string.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]* *[experimental]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) of the interaction that resulted in the soft navigation.

## Instance methods

- [InteractionContentfulPaint.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `InteractionContentfulPaint` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Description

The `InteractionContentfulPaint` provides a stream of paint updates attributable to an interaction.

At present this is scoped to increasing paint sizes, so it can be used to measure [Largest Contentful Paint (LCP)](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20Contentful%20Paint) for [Soft Navigations](https://developer.mozilla.org/en-US/docs/Glossary/Soft%20Navigation), however the API has been designed to allow for all paints relevant to an interaction to be emitted.

`InteractionContentfulPaint` is needed instead of using the [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) API, as that is only emitted per full page load and is finalized upon interaction (which is a necessary start to a soft navigation).

### Using `navigationId` and `interactionId`

For [Soft Navigations](https://developer.mozilla.org/en-US/docs/Glossary/Soft%20Navigation), paints happening before the URL is updated may be considered for the [Largest Contentful Paint (LCP)](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20Contentful%20Paint) of the soft navigation that is in flight. For the LCP case, [PerformanceSoftNavigation.getLargestInteractionContentfulPaint()](Web-API-PerformanceSoftNavigation-getLargestInteractionContentful--a4b19b706b.md) and [InteractionContentfulPaint.interactionId](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint/interactionId) are more effective at considering all relevant paints regardless of the `navigationId`, when calculating that metric.

### Relationship with Event Timing and INP

The [Event Timing API](Web-API-PerformanceEventTiming--aaca32221b.md) provides details about UIEvents — scheduling and processing durations, and total duration to next paint — but does not directly track the effects of those events, nor any future paints those effects might cause. It is intended to measure the responsiveness time during which a user receives no feedback, which should be kept to a minimum and forms the basis for metrics such as [Interaction to Next Paint (INP)](https://developer.mozilla.org/en-US/docs/Glossary/Interaction%20to%20Next%20Paint).

`InteractionContentfulPaint`, despite being similarly named to Interaction to Next Paint, serves a different purpose. `InteractionContentfulPaint` excludes non-contentful paints, which do count for Event Timing and INP but also measures additional paints beyond the first paint. It enables measuring the effects and content updates directly attributable to an interaction, resulting in a better understanding of the associated performance implications.

## Examples

### Observing interaction contentful paints

In the following example, a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) is registered to get the interaction contentful paints. The `buffered` flag is used to access data from before observer creation.

```js
const observer = new PerformanceObserver((list) => {
  for (const entry of list.getEntries()) {
    console.log("Interaction Contentful Paints:", entry.startTime, entry);
  }
});
observer.observe({ type: "interaction-contentful-paint", buffered: true });
```

### Observing interaction contentful paints specific to a soft navigation

One of the key uses of the `InteractionContentfulPaint` interface is to measure all contentful paints related to a [soft navigation](Web-API-PerformanceSoftNavigation--5894b4f55d.md) to calculate the [Largest Contentful Paint (LCP)](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20Contentful%20Paint) for that soft navigation.

To do this, it is recommended to use the [PerformanceSoftNavigation.interactionId](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation/interactionId) rather than the [PerformanceEntry.navigationId](Web-API-PerformanceEntry-navigationId--e89b0f0c6c.md), since some LCP candidates can happen before the soft navigation is defined (for paints, before the URL is updated) and will therefore have the old `navigationId`.

```js
let currentNavigationInteractionId = 1045; // hardcoded in this example

const observer = new PerformanceObserver((list) => {
  for (const entry of list.getEntries()) {
    if (entry.interactionId === currentNavigationInteractionId) {
      console.log("Soft LCP candidate:", entry.startTime, entry);
    }
  }
});
observer.observe({ type: "interaction-contentful-paint", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint)

## See also

- [Measuring soft navigations](https://developer.chrome.com/docs/web-platform/soft-navigations) on developer.chrome.com (2026)
