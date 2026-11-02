---
title: MDN — DOMRect
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMRect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2966a9798243021929d3ad61df27104b835422f920ea16e48a61d9a415e797ac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 240
---

# MDN — DOMRect

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMRect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domrect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domrect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DOMRect`

## Reference text

*[worker availability: see upstream page]*

A **`DOMRect`** describes the size and position of a rectangle.

The type of box represented by the `DOMRect` is specified by the method or property that returned it. For example, [Range.getBoundingClientRect()](https://developer.mozilla.org/en-US/docs/Web/API/Range/getBoundingClientRect) specifies the rectangle that bounds the content of the range using such objects.

It inherits from its parent, [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMRect)

## Constructor

- [DOMRect()](https://developer.mozilla.org/en-US/docs/Web/API/DOMRect/DOMRect)
  - : Creates a new `DOMRect` object.

## Instance properties

_`DOMRect` inherits properties from its parent, [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly). The difference is that they are not read-only anymore._

- [DOMRect.x](https://developer.mozilla.org/en-US/docs/Web/API/DOMRect/x)
  - : The x coordinate of the `DOMRect`'s origin (typically the top-left corner of the rectangle).
- [DOMRect.y](https://developer.mozilla.org/en-US/docs/Web/API/DOMRect/y)
  - : The y coordinate of the `DOMRect`'s origin (typically the top-left corner of the rectangle).
- [DOMRect.width](https://developer.mozilla.org/en-US/docs/Web/API/DOMRect/width)
  - : The width of the `DOMRect`.
- [DOMRect.height](https://developer.mozilla.org/en-US/docs/Web/API/DOMRect/height)
  - : The height of the `DOMRect`.
- [DOMRectReadOnly.top](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly/top) *[read-only]*
  - : Returns the top coordinate value of the `DOMRect` (has the same value as `y`, or `y + height` if `height` is negative).
- [DOMRectReadOnly.right](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly/right) *[read-only]*
  - : Returns the right coordinate value of the `DOMRect` (has the same value as `x + width`, or `x` if `width` is negative).
- [DOMRectReadOnly.bottom](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly/bottom) *[read-only]*
  - : Returns the bottom coordinate value of the `DOMRect` (has the same value as `y + height`, or `y` if `height` is negative).
- [DOMRectReadOnly.left](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly/left) *[read-only]*
  - : Returns the left coordinate value of the `DOMRect` (has the same value as `x`, or `x + width` if `width` is negative).

## Static methods

_`DOMRect` may also inherit static methods from its parent, [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly)._

- [DOMRect.fromRect()](https://developer.mozilla.org/en-US/docs/Web/API/DOMRect/fromRect_static)
  - : Creates a new `DOMRect` object with a given location and dimensions.

## Instance methods

_`DOMRect` may inherit methods from its parent, [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMRect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMRect)

## See also

- [DOMPoint](Web-API-DOMPoint--d32220380e.md)
