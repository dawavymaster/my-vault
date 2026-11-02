---
title: 'MDN — IntersectionObserver: observe() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/observe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f4679f5e2108405687f3195a47406e56712b9b6476773f26efcac553bcfe1fee
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 270
---

# MDN — IntersectionObserver: observe() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) · [IntersectionObserver: IntersectionObserver() constructor](Web-API-IntersectionObserver-IntersectionObserver--c4dd23bb95.md) · [IntersectionObserver: thresholds property](Web-API-IntersectionObserver-thresholds--7f09f3a0c9.md) · [IntersectionObserverEntry](Web-API-IntersectionObserverEntry--66b72c7b58.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/observe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/observe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/observe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IntersectionObserver.observe`

## Reference text

The **`observe()`** method of the [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) interface adds an element to the set of target elements being watched by the `IntersectionObserver`.
One observer has one set of thresholds and one root, but can watch multiple target elements for visibility changes in keeping with those.

To stop observing the element, call [IntersectionObserver.unobserve()](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/unobserve).

When the visibility of the specified element crosses over one of the observer's visibility thresholds (as listed in [IntersectionObserver.thresholds](Web-API-IntersectionObserver-thresholds--7f09f3a0c9.md)), the observer's callback is executed with an array of [IntersectionObserverEntry](Web-API-IntersectionObserverEntry--66b72c7b58.md) objects representing the intersection changes which occurred.
Note that this design allows multiple elements' intersection changes to be processed by a single call to the callback.

> [!NOTE]
> The observer [callback](Web-API-IntersectionObserver-IntersectionObserver--c4dd23bb95.md) will always fire the first render cycle after `observe()` is called, even if the observed element has not yet moved with respect to the viewport.
> This means that, for example, an element that is outside the viewport when `observe()` is called on it will result in the callback being immediately called with at least one [entry](Web-API-IntersectionObserverEntry--66b72c7b58.md) with [`intersecting`](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/isIntersecting) set to `false`.
> An element inside the viewport will result in the callback being immediately called with at least one entry with `intersecting` set to `true`.

## Syntax

```js-nolint
observe(targetElement)
```

### Parameters

- `targetElement`
  - : An [element](Web-API-Element--269bf6482f.md) whose visibility within the root is to be monitored.
    This element must be a descendant of the root element (or contained within the current document, if the root is the document's viewport).
    If this element is already being observed, this method does nothing.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
// Register IntersectionObserver
const io = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.intersectionRatio > 0) {
      // Add 'active' class if observation target is inside viewport
      entry.target.classList.add("active");
    } else {
      // Remove 'active' class otherwise
      entry.target.classList.remove("active");
    }
  });
});

// Declares what to observe, and observes its properties.
const boxElList = document.querySelectorAll(".box");
boxElList.forEach((el) => {
  io.observe(el);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/observe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/observe)

## See also

- [IntersectionObserver.unobserve()](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/unobserve)
