---
title: MDN — SVGGeometryElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGGeometryElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e667c567aab469557c38abfbd98bc2f720e331ce3efb012c09052c991f82a786
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — SVGGeometryElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`pointer-events` CSS property](../web-css/Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) · [pathLength](../web-svg/Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGGeometryElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svggeometryelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svggeometryelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGGeometryElement`

## Reference text

The `SVGGeometryElement` interface represents SVG elements whose rendering is defined by geometry with an equivalent path, and which can be filled and stroked. This includes paths and the basic shapes.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGGeometryElement)

## Instance properties

_This interface also inherits properties from its parent, [SVGGraphicsElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement)._

- [SVGGeometryElement.pathLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGGeometryElement/pathLength) *[read-only]*
  - : This property reflects the [pathLength](../web-svg/Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md) attribute.

## Instance methods

_This interface also inherits methods from its parent, [SVGGraphicsElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement)._

- [SVGGeometryElement.isPointInFill()](https://developer.mozilla.org/en-US/docs/Web/API/SVGGeometryElement/isPointInFill)
  - : Determines whether a given point is within the fill shape of an element. Normal hit testing rules apply; the value of the [pointer-events](../web-css/Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) property on the element determines whether a point is considered to be within the fill.
- [SVGGeometryElement.isPointInStroke()](https://developer.mozilla.org/en-US/docs/Web/API/SVGGeometryElement/isPointInStroke)
  - : Determines whether a given point is within the stroke shape of an element. Normal hit testing rules apply; the value of the [pointer-events](../web-css/Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) property on the element determines whether a point is considered to be within the stroke.
- [SVGGeometryElement.getTotalLength()](https://developer.mozilla.org/en-US/docs/Web/API/SVGGeometryElement/getTotalLength)
  - : Returns the user agent's computed value for the total length of the path in user units.
- [SVGGeometryElement.getPointAtLength()](https://developer.mozilla.org/en-US/docs/Web/API/SVGGeometryElement/getPointAtLength)
  - : Returns the point at a given distance along the path.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGGeometryElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGGeometryElement)
