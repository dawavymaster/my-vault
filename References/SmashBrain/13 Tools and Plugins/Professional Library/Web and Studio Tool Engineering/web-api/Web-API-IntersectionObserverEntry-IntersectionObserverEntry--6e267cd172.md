---
title: 'MDN — IntersectionObserverEntry: IntersectionObserverEntry() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/IntersectionObserverEntry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f8933845f4773e1b3855ae316645dbe897a5febe1856fbf9951760e66741195a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 340
upstream_status:
- experimental
---

# MDN — IntersectionObserverEntry: IntersectionObserverEntry() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getBoundingClientRect() method](Web-API-Element-getBoundingClientRect--9a9c63429b.md) · [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) · [IntersectionObserverEntry](Web-API-IntersectionObserverEntry--66b72c7b58.md) · [Intersection Observer API](Web-API-Intersection_Observer_API--1f86403826.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/IntersectionObserverEntry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserverentry/intersectionobserverentry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserverentry/intersectionobserverentry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.IntersectionObserverEntry.IntersectionObserverEntry`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/IntersectionObserverEntry)

The **`IntersectionObserverEntry()`** constructor creates and returns a new [IntersectionObserverEntry](Web-API-IntersectionObserverEntry--66b72c7b58.md) object.

> [!NOTE]
> In typical usage, you don't need to call this constructor yourself. `IntersectionObserverEntry` objects are created automatically by the browser and delivered to the [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) callback when an intersection is observed, or returned by [IntersectionObserver.takeRecords()](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/takeRecords).

## Syntax

```js-nolint
new IntersectionObserverEntry(intersectionObserverEntryInit)
```

### Parameters

- `intersectionObserverEntryInit`
  - : An object with the following properties, all of which are required:
    - `boundingClientRect`
      - : An object specifying the location and dimensions of the target element's bounding rectangle, with `x`, `y`, `width`, and `height` properties. This corresponds to the rectangle returned by [Element.getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md).
    - `intersectionRatio`
      - : A number representing the ratio of the `intersectionRect` area to the `boundingClientRect` area. If the `boundingClientRect` area is zero, this is 1 if `isIntersecting` is `true`, and 0 if not.
    - `intersectionRect`
      - : An object specifying the location and dimensions of the target's visible area within the root's intersection rectangle, with `x`, `y`, `width`, and `height` properties.
    - `isIntersecting`
      - : A boolean value which is `true` if the target element intersects with the intersection observer's root, or `false` otherwise.
    - `isVisible`
      - : A boolean value which is `true` if the target element has been determined to be fully visible and unoccluded, with no visual effects that would alter its display on screen. A value of `false` means either that the target has compromised visibility, or that this determination could not be made.
    - `rootBounds`
      - : An object specifying the location and dimensions of the root's intersection rectangle, with `x`, `y`, `width`, and `height` properties, or `null`.
    - `target`
      - : The [Element](Web-API-Element--269bf6482f.md) whose intersection with the root changed.
    - `time`
      - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the time at which the intersection was recorded, relative to the `IntersectionObserver`'s [time origin](Web-API-Performance-timeOrigin--5950c71a45.md).

### Return value

A new [IntersectionObserverEntry](Web-API-IntersectionObserverEntry--66b72c7b58.md) object whose properties are initialized to the values specified in `intersectionObserverEntryInit`.

## Examples

### Creating an IntersectionObserverEntry

This example creates a basic `IntersectionObserverEntry` describing a fully visible element. While you can construct an entry manually like this, in practice these objects are created by the browser and passed to your [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) callback automatically.

```js
const entry = new IntersectionObserverEntry({
  time: performance.now(),
  rootBounds: { x: 0, y: 0, width: 1024, height: 768 },
  boundingClientRect: { x: 10, y: 20, width: 200, height: 100 },
  intersectionRect: { x: 10, y: 20, width: 200, height: 100 },
  isIntersecting: true,
  isVisible: false,
  intersectionRatio: 1.0,
  target: document.body,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/IntersectionObserverEntry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/IntersectionObserverEntry)

## See also

- [IntersectionObserverEntry](Web-API-IntersectionObserverEntry--66b72c7b58.md)
- [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md)
- [Intersection Observer API](Web-API-Intersection_Observer_API--1f86403826.md)
