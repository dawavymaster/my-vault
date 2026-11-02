---
title: MDN — SVGRect
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGRect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 26f2661211b7ec53fbf0f664a8669d56012867bef037c66427559fae7a4cccdd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — SVGRect

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md) · [DOMRect](Web-API-DOMRect--644afed58e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGRect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgrect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgrect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGRect`

## Reference text

The **`SVGRect`**, an alias for [DOMRect](Web-API-DOMRect--644afed58e.md), represents a rectangle. Rectangles consist of an `x` and `y` coordinate pair identifying a minimum `x` value, a minimum `y` value, and a `width` and `height`, which are constrained to be non-negative.

An `SVGRect` object can be designated as read only, which means that attempts to modify the object will result in an exception being thrown.

## Instance properties

- [SVGRect.x](https://developer.mozilla.org/en-US/docs/Web/API/SVGRect/x)
  - : The exact effect of this coordinate depends on each element. If the attribute is not specified, the effect is as if a value of `0` were specified.
- [SVGRect.y](https://developer.mozilla.org/en-US/docs/Web/API/SVGRect/y)
  - : The exact effect of this coordinate depends on each element. If the attribute is not specified, the effect is as if a value of `0` were specified.
- [SVGRect.width](https://developer.mozilla.org/en-US/docs/Web/API/SVGRect/width)
  - : This represents the width of the rectangle. A value that is negative results to an error. A value of `0` disables rendering of the element
- [SVGRect.height](https://developer.mozilla.org/en-US/docs/Web/API/SVGRect/height)
  - : This represents the height of the rectangle. A value that is negative results to an error. A value of `0` disables rendering of the element.

## Instance methods

None.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGRect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGRect)

## See also

- [DOMRect](Web-API-DOMRect--644afed58e.md)
- [DOMPoint](Web-API-DOMPoint--d32220380e.md) alias [SVGPoint](https://developer.mozilla.org/en-US/docs/Web/API/SVGPoint)
- [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) alias [SVGMatrix](https://developer.mozilla.org/en-US/docs/Web/API/SVGMatrix)
