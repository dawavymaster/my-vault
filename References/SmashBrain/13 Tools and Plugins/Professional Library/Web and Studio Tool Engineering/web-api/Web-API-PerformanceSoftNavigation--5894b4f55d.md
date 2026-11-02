---
title: MDN — PerformanceSoftNavigation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c5f2a90e290d33ad521e5e3982517a6e87b655ab10ba0693e38cf329fd289a0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 319
upstream_status:
- experimental
---

# MDN — PerformanceSoftNavigation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: name property](Web-API-PerformanceEntry-name--186f495e5e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancesoftnavigation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancesoftnavigation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceSoftNavigation`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation)

The `PerformanceSoftNavigation` interface provides timing information about [soft navigations](https://developer.mozilla.org/en-US/docs/Glossary/soft%20navigation) as used by client-side routing on [single-page application (SPA)](https://developer.mozilla.org/en-US/docs/Glossary/SPA) sites. It is emitted when a browser observes a soft navigation to have taken place.

## Instance properties

This interface directly defines the following properties:

- [PerformanceSoftNavigation.interactionId](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation/interactionId) *[read-only]* *[experimental]*
  - : The id of the interaction that resulted in the soft navigation.
- [PerformanceSoftNavigation.navigationType](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation/navigationType) *[read-only]* *[experimental]*
  - : The type of the navigation.
- [PerformanceSoftNavigation.paintTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation/paintTime) *[read-only]* *[experimental]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) of when the first rendering phase ended and the paint phase started.
- [PerformanceSoftNavigation.presentationTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation/presentationTime) *[read-only]* *[experimental]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) of when the first painted pixels were actually drawn on the screen.

It also extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties, qualifying and constraining them as described:

- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]* *[experimental]*
  - : Returns `"soft-navigation"`.
- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]* *[experimental]*
  - : Returns the result of [PerformanceSoftNavigation.presentationTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation/presentationTime) - [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md).
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]* *[experimental]*
  - : The new URL navigated to.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]* *[experimental]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) of the interaction that resulted in the soft navigation.

## Instance methods

- [PerformanceSoftNavigation.getLargestInteractionContentfulPaint()](Web-API-PerformanceSoftNavigation-getLargestInteractionContentful--a4b19b706b.md) *[experimental]*
  - : Returns the current largest [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) for this soft navigation.
- [PerformanceSoftNavigation.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `PerformanceSoftNavigation` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Description

The `PerformanceSoftNavigation` interface is driven by the browser observing the following:

- A [trusted](https://developer.mozilla.org/en-US/docs/Web/API/Event/isTrusted) user interaction.
- A visible, [contentful paint](https://developer.mozilla.org/en-US/docs/Glossary/Contentful%20Paint) as a result of that interaction updating the screen.
- A URL update in the user's address bar as a result of that interaction.

Having the browser provide this rather than a routing framework calling an API to emit this entry allows SPA performance timing to be measured consistently regardless of how different applications handle navigations (for example, updating the URL at the start or the end of navigation processing).

The `PerformanceSoftNavigation` interface allows developers to measure SPA performance metrics such as:

- [First Contentful Paint (FCP)](https://developer.mozilla.org/en-US/docs/Glossary/First%20Contentful%20Paint): Can be measured as the first paint from the soft navigation time.
- [Largest Contentful Paint (LCP)](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20Contentful%20Paint): Can be measured via the [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) for the soft navigation.
- [Cumulative Layout Shift (CLS)](https://developer.mozilla.org/en-US/docs/Glossary/CLS): Can be calculated between navigations.
- [Interaction to Next Paint (INP)](https://developer.mozilla.org/en-US/docs/Glossary/Interaction%20to%20Next%20Paint): Can be calculated between navigations.

## Examples

### Observing soft navigations

In the following example, a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) is used to log the soft navigations. The `buffered` flag is used to access data from before observer creation.

```js
const observer = new PerformanceObserver((list) => {
  for (const entry of list.getEntries()) {
    console.log("Soft Nav:", entry.startTime, entry.name);
  }
});
observer.observe({ type: "soft-navigation", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation)

## See also

- [Measuring soft navigations](https://developer.chrome.com/docs/web-platform/soft-navigations) on developer.chrome.com (2026)
