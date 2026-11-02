---
title: 'MDN — Document: prerenderingchange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/prerenderingchange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f5fa7d1b7b8378697badc221bc088a397670dbafffffebcd868506d88f8a087f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
upstream_status:
- experimental
---

# MDN — Document: prerenderingchange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: prerendering property](Web-API-Document-prerendering--f409d059ab.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [Speculation Rules API](Web-API-Speculation_Rules_API--f372be217e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/prerenderingchange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/prerenderingchange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/prerenderingchange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Document.prerenderingchange_event`

## Reference text

[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/API/Document/prerenderingchange_event)

The **`prerenderingchange`** event is fired on a prerendered document when it is activated (i.e., the user views the page).

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("prerenderingchange", (event) => { })

onprerenderingchange = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

### Preventing code from running during prerendering

The example shows how to defer code, that would otherwise run during prerendering, until after page activation.
This is useful for deferring analytics code, which is only relevant when and if the page is actually viewed.

The code checks if prerendering is running using [Document.prerendering](Web-API-Document-prerendering--f409d059ab.md), and if so adds an event listener to run an analytics initialization function once the page is activated.
On a page that is not prerendering the analytics code is run immediately.

```js
if (document.prerendering) {
  document.addEventListener("prerenderingchange", initAnalytics, {
    once: true,
  });
} else {
  initAnalytics();
}
```

Note that this kind of code should not be used for measuring how often a prerender is activated, because the code may run after a prerendered page has already activated.

> [!NOTE]
> See the [Speculation Rules API](Web-API-Speculation_Rules_API--f372be217e.md) landing page and particularly the [Unsafe speculative loading conditions](Web-API-Speculation_Rules_API--f372be217e.md) section for more information on the kinds of activities you might wish to delay until after prerendering has finished.

### Measuring prerendering activations

This code shows how to measure how often a prerender is activated.
It uses the `prerenderingchange` to track activation events, and [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md) to track navigation activations.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/prerenderingchange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/prerenderingchange_event)

## See also

- [Speculation Rules API](Web-API-Speculation_Rules_API--f372be217e.md)
- [prerendering](Web-API-Document-prerendering--f409d059ab.md) property
- [PerformanceNavigationTiming.activationStart](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/activationStart) property
