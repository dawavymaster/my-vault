---
title: MDN — SVGFETurbulenceElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b185d6c33dcfd9e46cf0f1f99c990f701bc817d2832f22dd95f9f20c2547fdf9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 268
---

# MDN — SVGFETurbulenceElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) · [stitchTiles](../web-svg/Web-SVG-Reference-Attribute-stitchTiles--d5e04c28ce.md) · [type](../web-svg/Web-SVG-Reference-Attribute-type--363e247f95.md) · [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeturbulenceelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeturbulenceelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGFETurbulenceElement`

## Reference text

The **`SVGFETurbulenceElement`** interface corresponds to the [feTurbulence](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement)

## Instance properties

_This interface also inherits properties from its parent interface, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGFETurbulenceElement.baseFrequencyX](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement/baseFrequencyX) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the X component of the [baseFrequency](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/baseFrequency) attribute of the given element.
- [SVGFETurbulenceElement.baseFrequencyY](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement/baseFrequencyY) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the Y component of the [baseFrequency](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/baseFrequency) attribute of the given element.
- [SVGFETurbulenceElement.height](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement/height) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) attribute of the given element.
- [SVGFETurbulenceElement.numOctaves](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement/numOctaves) *[read-only]*
  - : An [SVGAnimatedInteger](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedInteger) corresponding to the [numOctaves](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/numOctaves) attribute of the given element.
- [SVGFETurbulenceElement.result](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement/result) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) attribute of the given element.
- [SVGFETurbulenceElement.seed](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement/seed) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [seed](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/seed) attribute of the given element.
- [SVGFETurbulenceElement.stitchTiles](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement/stitchTiles) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [stitchTiles](../web-svg/Web-SVG-Reference-Attribute-stitchTiles--d5e04c28ce.md) attribute of the given element. It takes one of the `SVG_STITCHTYPE_*` constants defined on this interface.
- [SVGFETurbulenceElement.type](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement/type) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [type](../web-svg/Web-SVG-Reference-Attribute-type--363e247f95.md) attribute of the given element. It takes one of the `SVG_TURBULENCE_TYPE_*` constants defined on this interface.
- [SVGFETurbulenceElement.width](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement/width) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md) attribute of the given element.
- [SVGFETurbulenceElement.x](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement/x) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute of the given element.
- [SVGFETurbulenceElement.y](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement/y) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) attribute of the given element.

## Instance methods

_This interface does not provide any specific methods, but implements those of its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

## Static properties

- `SVG_TURBULENCE_TYPE_UNKNOWN` (0)
  - : The type is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_TURBULENCE_TYPE_FRACTALNOISE` (1)
  - : Corresponds to the value `fractalNoise`.
- `SVG_TURBULENCE_TYPE_TURBULENCE` (2)
  - : Corresponds to the value `turbulence`.
- `SVG_STITCHTYPE_UNKNOWN` (0)
  - : The type is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_STITCHTYPE_STITCH` (1)
  - : Corresponds to the value `stitch`.
- `SVG_STITCHTYPE_NOSTITCH` (2)
  - : Corresponds to the value `noStitch`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETurbulenceElement)

## See also

- [feTurbulence](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence)
