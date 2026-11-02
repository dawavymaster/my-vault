---
title: 'MDN — Document: prerendering property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/prerendering
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c2cfd0945c25832734f57a11f55ca91feab32497b89c821fbcb3ee676b1c1488
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
upstream_status:
- experimental
---

# MDN — Document: prerendering property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: prerenderingchange event](Web-API-Document-prerenderingchange_event--94010a1258.md) · [Speculation Rules API](Web-API-Speculation_Rules_API--f372be217e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/prerendering) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/prerendering/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/prerendering/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Document.prerendering`

## Reference text

[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/API/Document/prerendering)

The **`prerendering`** read-only property of the [Document](Web-API-Document--50ea3a2869.md) interface returns `true` if the document is currently in the process of prerendering, as initiated via the [Speculation Rules API](Web-API-Speculation_Rules_API--f372be217e.md).

## Value

A boolean. Returns `true` if the document is currently in the process of prerendering, and `false` if it is not. `false` will be returned for documents that have finished prerendering, and documents that were not prerendered.

## Examples

To run an activity while the page is prerendering, you can check for the `prerendering` property. You could for example run some analytics:

```js
if (document.prerendering) {
  analytics.sendInfo("got this far during prerendering!");
}
```

When a prerendered document is activated, [PerformanceNavigationTiming.activationStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/activationStart) is set to a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) value representing the time between when the prerender was started and the document was actually activated. The following function can check for prerendering _and_ prerendered pages:

```js
function pagePrerendered() {
  return (
    document.prerendering ||
    performance.getEntriesByType("navigation")[0]?.activationStart > 0
  );
}
```

When the prerendered page is activated by the user viewing the page, the [prerenderingchange](Web-API-Document-prerenderingchange_event--94010a1258.md) event will fire. This can be used to enable activities that previously would be started by default on page load but which you wish to delay until the page is actually viewed by the user. The following code sets up an event listener to run a function once prerendering has finished, on a prerendered page, or runs it immediately on a non-prerendered page:

```js
if (document.prerendering) {
  document.addEventListener("prerenderingchange", initAnalytics, {
    once: true,
  });
} else {
  initAnalytics();
}
```

> [!NOTE]
> See the [Speculation Rules API](Web-API-Speculation_Rules_API--f372be217e.md) landing page and particularly the [Unsafe speculative loading conditions](Web-API-Speculation_Rules_API--f372be217e.md) section for more information on the kinds of activities you might wish to delay.

To measure how often a prerender is activated, combine all three APIs: `document.prerendering` to detect cases where the page is currently prerendering, `prerenderingchange` to watch for activations in that case, and `activationStart` to check for cases where the page was prerendered in the past.

```js
if (document.prerendering) {
  document.addEventListener(
    "prerenderingchange",
    () => {
      console.log("Prerender activated after this script ran");
    },
    { once: true },
  );
} else if (performance.getEntriesByType("navigation")[0]?.activationStart > 0) {
  console.log("Prerender activated before this script ran");
} else {
  console.log("This page load was not via prerendering");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/prerendering)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/prerendering)

## See also

- [Speculation Rules API](Web-API-Speculation_Rules_API--f372be217e.md)
- [prerenderingchange](Web-API-Document-prerenderingchange_event--94010a1258.md) event
- [PerformanceNavigationTiming.activationStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/activationStart) property
