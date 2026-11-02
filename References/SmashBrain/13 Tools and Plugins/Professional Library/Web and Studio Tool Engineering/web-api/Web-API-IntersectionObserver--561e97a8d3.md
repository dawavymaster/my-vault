---
title: MDN — IntersectionObserver
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 64cf059a39ea8c168e7f120adb761aed79c0b905688e660c1863e6e91d7bfbdb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 404
---

# MDN — IntersectionObserver

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element](Web-API-Element--269bf6482f.md) · [IntersectionObserver: IntersectionObserver() constructor](Web-API-IntersectionObserver-IntersectionObserver--c4dd23bb95.md) · [IntersectionObserver: observe() method](Web-API-IntersectionObserver-observe--7c9207e939.md) · [IntersectionObserver: root property](Web-API-IntersectionObserver-root--1497119de3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IntersectionObserver`

## Reference text

The **`IntersectionObserver`** interface of the [Intersection Observer API](Web-API-Intersection_Observer_API--1f86403826.md) provides a way to asynchronously observe changes in the intersection of a target element with an ancestor element or with a top-level document's [viewport](../glossary/Glossary-Viewport--80a2af57d9.md). The ancestor element or viewport is referred to as the root.

When an `IntersectionObserver` is created, it's configured to watch for given ratios of visibility within the root. The configuration cannot be changed once the `IntersectionObserver` is created, so a given observer object is only useful for watching for specific changes in degree of visibility; however, you can watch multiple target elements with the same observer.

## Constructor

- [IntersectionObserver()](Web-API-IntersectionObserver-IntersectionObserver--c4dd23bb95.md)
  - : Creates a new `IntersectionObserver` object which will execute a specified callback function when it detects that a target element's visibility has crossed one or more thresholds.

## Instance properties

- [IntersectionObserver.delay](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/delay) *[read-only]* *[experimental]*
  - : An integer indicating the minimum delay between notifications from this observer.
- [IntersectionObserver.root](Web-API-IntersectionObserver-root--1497119de3.md) *[read-only]*
  - : The [Element](Web-API-Element--269bf6482f.md) or [Document](Web-API-Document--50ea3a2869.md) whose bounds are used as the bounding box when testing for intersection. If no `root` value was passed to the constructor or its value is `null`, the top-level document's viewport is used.
- [IntersectionObserver.rootMargin](Web-API-IntersectionObserver-rootMargin--d696cfa923.md) *[read-only]*
  - : An offset rectangle applied to the root's [bounding box](https://developer.mozilla.org/en-US/docs/Glossary/bounding%20box) when calculating intersections, effectively shrinking or growing the root for calculation purposes. The value returned by this property may not be the same as the one specified when calling the constructor as it may be changed to match internal requirements. Each offset can be expressed in pixels (`px`) or percentages (`%`). The default is "0px 0px 0px 0px".
- [IntersectionObserver.scrollMargin](Web-API-IntersectionObserver-scrollMargin--8e6a3d93e6.md) *[read-only]*
  - : An offset rectangle applied to each [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) on the path from intersection root to target, effectively shrinking or growing the clip rectangles used to calculate intersections.
    The value returned by this property may not be the same as the one specified when calling the constructor.
- [IntersectionObserver.thresholds](Web-API-IntersectionObserver-thresholds--7f09f3a0c9.md) *[read-only]*
  - : A list of thresholds, sorted in increasing numeric order, where each threshold is a ratio of intersection area to bounding box area of an observed target. Notifications for a target are generated when any of the thresholds are crossed for that target. If no value was passed to the constructor, 0 is used.
- [IntersectionObserver.trackVisibility](Web-API-IntersectionObserver-trackVisibility--62793003cb.md) *[read-only]* *[experimental]*
  - : A boolean indicating whether this `IntersectionObserver` is checking that the target does not have compromised visibility.

## Instance methods

- [IntersectionObserver.disconnect()](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/disconnect)
  - : Stops the `IntersectionObserver` object from observing any target.
- [IntersectionObserver.observe()](Web-API-IntersectionObserver-observe--7c9207e939.md)
  - : Tells the `IntersectionObserver` a target element to observe.
- [IntersectionObserver.takeRecords()](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/takeRecords)
  - : Returns an array of [IntersectionObserverEntry](Web-API-IntersectionObserverEntry--66b72c7b58.md) objects for all observed targets.
- [IntersectionObserver.unobserve()](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/unobserve)
  - : Tells the `IntersectionObserver` to stop observing a particular target element.

## Examples

```js
const intersectionObserver = new IntersectionObserver((entries) => {
  // If intersectionRatio is 0, the target is out of view
  // and we do not need to do anything.
  if (entries[0].intersectionRatio <= 0) return;

  loadItems(10);
  console.log("Loaded new items");
});
// start observing
intersectionObserver.observe(document.querySelector(".scrollerFooter"));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver)

## See also

- [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md)
- [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md)
- [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md)
