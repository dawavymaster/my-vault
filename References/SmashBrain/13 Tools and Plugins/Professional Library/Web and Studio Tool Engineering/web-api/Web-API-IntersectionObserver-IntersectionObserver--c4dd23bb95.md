---
title: 'MDN — IntersectionObserver: IntersectionObserver() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/IntersectionObserver
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1b240034aac052a5d7b6dc5437b7ae1454484df531d89e85805280694eff99c1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 716
---

# MDN — IntersectionObserver: IntersectionObserver() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element](Web-API-Element--269bf6482f.md) · [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) · [IntersectionObserver: observe() method](Web-API-IntersectionObserver-observe--7c9207e939.md) · [IntersectionObserverEntry](Web-API-IntersectionObserverEntry--66b72c7b58.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/IntersectionObserver) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/intersectionobserver/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/intersectionobserver/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.IntersectionObserver.IntersectionObserver`

## Reference text

The **`IntersectionObserver()`** constructor creates and returns a new [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) object.

## Syntax

```js-nolint
new IntersectionObserver(callback)
new IntersectionObserver(callback, options)
```

### Parameters

- `callback`
  - : A function which is called when the percentage of the target element that is visible crosses a threshold.
    The callback receives as input two parameters:
    - `entries`
      - : An array of [IntersectionObserverEntry](Web-API-IntersectionObserverEntry--66b72c7b58.md) objects, each representing one threshold which was crossed, either becoming more or less visible than the percentage specified by that threshold.
        You should not assume the number of entries, because multiple threshold-crossing events may be reported in a single callback invocation.
        The entries are dispatched using a queue, so they should be ordered by the time they were generated, but you should preferably use [IntersectionObserverEntry.time](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/time) to correctly order them.
    - `observer`
      - : The [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) for which the callback is being invoked.

- `options` *[optional]*
  - : An optional object which customizes the observer.

    You can provide any combination (or none) of the following options:
    - `delay`
      - : A number specifying the minimum permitted delay between notifications from the observer, in milliseconds.

        The delay is used to limit the rate at which notifications will be provided when tracking visibility, as this is a computationally intensive operation.
        The recommendation when tracking visibility is that you set the delay to the largest tolerable value.

        When [`trackVisibility`](#trackvisibility) is `true` the minimum value is 100.
        The browser will set the value to 100 if any smaller value is used, or if the value is not specified.
        The default value is 0.

    - `root`
      - : An [Element](Web-API-Element--269bf6482f.md) or [Document](Web-API-Document--50ea3a2869.md) object which is an ancestor of the intended target, whose bounding rectangle will be considered the viewport.
        Any part of the target not visible in the visible area of the `root` is not considered visible.
        If not specified, the observer uses the document's
        viewport as the root, with no margin, and a 0% threshold (meaning that even a one-pixel change is enough to trigger a callback).
    - `rootMargin`
      - : A string which specifies a set of offsets to add to the root's [bounding_box](https://developer.mozilla.org/en-US/docs/Glossary/bounding_box) when calculating intersections, effectively shrinking
        or growing the root for calculation purposes. Each offset value can be only expressed in pixels (`px`) or percentages (`%`).
        The syntax is approximately the same as that for the CSS [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) property;
        see [The intersection root and root margin](Web-API-Intersection_Observer_API--1f86403826.md) for more information on how the margin works and the syntax.
        The default is "0px 0px 0px 0px".
    - `scrollMargin`
      - : A string that specifies the offsets to add to every [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) on path to the target when calculating intersections, effectively shrinking or growing the clip rectangles used to calculate intersections.
        This allows, for example, better observation of targets inside nested scroll containers that are currently clipped away by the scroll containers.
        The syntax is the same as `rootMargin`.
        The default is "0px 0px 0px 0px".
    - `threshold`
      - : Either a single number or an array of numbers between 0.0 and 1.0, specifying a ratio of intersection area to total bounding box area for the observed target.
        A value of 0.0 means that even a single visible pixel counts as the target being visible.
        1.0 means that the entire target element is visible.
        See [Thresholds](Web-API-Intersection_Observer_API--1f86403826.md) for a more in-depth description of how thresholds are used.
        The default is a threshold of "0".
    - `trackVisibility`
      - : A boolean indicating whether the observer should track visibility.

        When `true`, the browser will check that the target does not have compromised visibility when calculating intersections;
        for example, that it hasn't been covered by other elements or potentially been distorted or hidden by a filter, reduced opacity, or some transform.

        Tracking visibility is an expensive operation, and should only be done when necessary.
        A [`delay`](#delay) should also be set when this value is `true`.
        The default is `false`.

### Return value

A new [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) which can be used to watch for the visibility of a target element within the specified `root` crossing through any of the specified visibility `threshold`s.

Call its [observe()](Web-API-IntersectionObserver-observe--7c9207e939.md) method to begin watching for the visibility changes on a given target.

### Exceptions

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The specified `rootMargin` or `scrollMargin` is invalid.
- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : One or more of the values in `threshold` is outside the range 0.0 to 1.0.

## Examples

This example creates a new intersection observer which calls the function `myObserverCallback` every time the visible area of the element being observed changes by at least 10%.

```js
let observer = new IntersectionObserver(myObserverCallback, { threshold: 0.1 });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/IntersectionObserver)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/IntersectionObserver)
