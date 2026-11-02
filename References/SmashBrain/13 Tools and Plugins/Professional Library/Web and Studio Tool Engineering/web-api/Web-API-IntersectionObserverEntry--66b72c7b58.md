---
title: MDN — IntersectionObserverEntry
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3a0ebf9e80bb34e6f2693e582bee4aa4321249c0dcd03ecd55526a6cf6d01518
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — IntersectionObserverEntry

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getBoundingClientRect() method](Web-API-Element-getBoundingClientRect--9a9c63429b.md) · [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) · [IntersectionObserverEntry: IntersectionObserverEntry() constructor](Web-API-IntersectionObserverEntry-IntersectionObserverEntry--6e267cd172.md) · [IntersectionObserverEntry: intersectionRatio property](Web-API-IntersectionObserverEntry-intersectionRatio--78dc9cb66b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserverentry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserverentry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IntersectionObserverEntry`

## Reference text

The **`IntersectionObserverEntry`** interface of the [Intersection Observer API](Web-API-Intersection_Observer_API--1f86403826.md) describes the intersection between the target element and its root container at a specific moment of transition.

Instances of `IntersectionObserverEntry` are delivered to an [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) callback in its `entries` parameter; otherwise, these objects can only be obtained by calling [IntersectionObserver.takeRecords()](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/takeRecords).

## Constructor

- [IntersectionObserverEntry()](Web-API-IntersectionObserverEntry-IntersectionObserverEntry--6e267cd172.md) *[experimental]*
  - : Creates a new `IntersectionObserverEntry` object.

## Instance properties

- [IntersectionObserverEntry.boundingClientRect](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/boundingClientRect) *[read-only]*
  - : Returns the bounds rectangle of the target element as a [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly). The bounds are computed as described in the documentation for [Element.getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md).
- [IntersectionObserverEntry.intersectionRatio](Web-API-IntersectionObserverEntry-intersectionRatio--78dc9cb66b.md) *[read-only]*
  - : Returns the ratio of the `intersectionRect` to the `boundingClientRect`.
- [IntersectionObserverEntry.intersectionRect](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/intersectionRect) *[read-only]*
  - : Returns a [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly) representing the target's visible area.
- [IntersectionObserverEntry.isIntersecting](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/isIntersecting) *[read-only]*
  - : A Boolean value which is `true` if the target element intersects with the intersection observer's root. If this is `true`, then, the `IntersectionObserverEntry` describes a transition into a state of intersection; if it's `false`, then you know the transition is from intersecting to not-intersecting.
- [IntersectionObserverEntry.rootBounds](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/rootBounds) *[read-only]*
  - : Returns a [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly) for the intersection observer's root.
- [IntersectionObserverEntry.target](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/target) *[read-only]*
  - : The [Element](Web-API-Element--269bf6482f.md) whose intersection with the root changed.
- [IntersectionObserverEntry.time](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/time) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the time at which the intersection was recorded, relative to the `IntersectionObserver`'s [time origin](Web-API-Performance-timeOrigin--5950c71a45.md).

## Instance methods

_This interface has no methods._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry)
