---
title: MDN — Resize Observer API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Resize_Observer_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 00c005bd2998a3795b67d171917347c4c99a86bd746f081fb98799969b06cdf3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 571
---

# MDN — Resize Observer API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: getBoundingClientRect() method](Web-API-Element-getBoundingClientRect--9a9c63429b.md) · [Intersection Observer API](Web-API-Intersection_Observer_API--1f86403826.md) · [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md) · [ResizeObserverEntry](Web-API-ResizeObserverEntry--9135278775.md) · [Window: getComputedStyle() method](Web-API-Window-getComputedStyle--102473702f.md) · [Window: matchMedia() method](Web-API-Window-matchMedia--8e8b5413b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Resize_Observer_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resize_observer_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resize_observer_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.ResizeObserver`

## Reference text

[MDN DefaultAPISidebar — Resize Observer API](https://developer.mozilla.org/en-US/docs/Web/API/Resize_Observer_API)

The Resize Observer API provides a performant mechanism by which code can monitor an element for changes to its size, with notifications being delivered to the observer each time the size changes.

## Concepts and usage

There are a whole raft of use cases for responsive design techniques (and others besides) that respond to changes in an element's size, but previously their implementations have often been hacky and/or brittle.

For example, [media queries](../web-css/Web-CSS-Guides-Media_queries--5f79203313.md) / [window.matchMedia](Web-API-Window-matchMedia--8e8b5413b9.md) are great for updating layouts at specific points when the viewport changes sizes, but what if you want to change layout in response to a specific element's size changing, which isn't the outer container?

To achieve this, a limited solution would be to listen to changes to a suitable event that hints at the element you are interested in changing size (e.g., the window [resize event](Web-API-Window-resize_event--6c708211e3.md)), then figure out what the new dimensions or other features of the element after a resize using [Element.getBoundingClientRect](Web-API-Element-getBoundingClientRect--9a9c63429b.md) or [Window.getComputedStyle](Web-API-Window-getComputedStyle--102473702f.md), for example.

Such a solution tends to only work for limited use cases, be bad for performance (continually calling the above methods would result in a big performance hit), and often won't work when the browser window size is not changed.

The Resize Observer API provides a solution to exactly these kinds of problems, and more besides, allowing you to easily observe and respond to changes in the size of an element's content or border box in a performant way. It provides a JavaScript solution to the often-discussed lack of [element queries](https://www.xanthir.com/b4PR0) in the web platform.

Usage is simple, and pretty much the same as other observers, such as [Performance Observer](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver) or [Intersection Observer](Web-API-Intersection_Observer_API--1f86403826.md) — you create a new [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md) object using the [`ResizeObserver()`](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserver/ResizeObserver) constructor, then use [ResizeObserver.observe()](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserver/observe) to make it look for changes to a specific element's size. A callback function set up inside the constructor then runs every time the size changes, providing access to the new dimensions and allowing you to do anything you like in response to those changes.

## Interfaces

- [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md)
  - : Provides the ability to register new observers and to start and stop observing elements.
- [ResizeObserverEntry](Web-API-ResizeObserverEntry--9135278775.md)
  - : Describes a single element which has been resized, identifying the element and its new size.

## Examples

You find a couple of simple examples on our GitHub repo:

- [resize-observer-border-radius.html](https://mdn.github.io/dom-examples/resize-observer/resize-observer-border-radius.html) ([see source](https://github.com/mdn/dom-examples/blob/main/resize-observer/resize-observer-border-radius.html)): A simple example with a green box, sized as a percentage of the viewport size. When the viewport size is changed, the box's rounded corners change in proportion to the size of the box. We could just implement this using [border-radius](../web-css/Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) with a percentage, but that quickly leads to ugly-looking elliptical corners, whereas the above solution gives you nice round corners that scale with the box size.
- [resize-observer-text.html](https://mdn.github.io/dom-examples/resize-observer/resize-observer-text.html) ([see source](https://github.com/mdn/dom-examples/blob/main/resize-observer/resize-observer-text.html)): Here we use the resize observer to change the [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) of a header and paragraph as a slider's value is changed causing the containing `<div>` to change width. This shows that you can respond to changes in an element's size, even if they have nothing to do with the viewport.

The code will usually follow this kind of pattern (taken from resize-observer-border-radius.html):

```js
const resizeObserver = new ResizeObserver((entries) => {
  const calcBorderRadius = (size1, size2) =>
    `${Math.min(100, size1 / 10 + size2 / 10)}px`;

  for (const entry of entries) {
    if (entry.borderBoxSize) {
      entry.target.style.borderRadius = calcBorderRadius(
        entry.borderBoxSize[0].inlineSize,
        entry.borderBoxSize[0].blockSize,
      );
    } else {
      entry.target.style.borderRadius = calcBorderRadius(
        entry.contentRect.width,
        entry.contentRect.height,
      );
    }
  }
});

resizeObserver.observe(document.querySelector("div"));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Resize_Observer_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Resize_Observer_API)

## See also

- [ResizeObserver: It's Like document.onresize for Elements](https://web.dev/articles/resize-observer)
