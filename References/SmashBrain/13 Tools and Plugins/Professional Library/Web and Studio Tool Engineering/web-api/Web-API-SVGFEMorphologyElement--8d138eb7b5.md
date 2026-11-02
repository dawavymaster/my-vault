---
title: MDN — SVGFEMorphologyElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f9e8ccfd40a789ceae05b8eac76ce03ae19f0b070c9ab5e3b5ebfce87af6c16
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — SVGFEMorphologyElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) · [operator](../web-svg/Web-SVG-Reference-Attribute-operator--f1c52a7908.md) · [radius](../web-svg/Web-SVG-Reference-Attribute-radius--5bcb01ea91.md) · [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfemorphologyelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfemorphologyelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGFEMorphologyElement`

## Reference text

The **`SVGFEMorphologyElement`** interface corresponds to the [feMorphology](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement)

## Instance properties

_This interface also inherits properties from its parent interface, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGFEMorphologyElement.height](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement/height) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) attribute of the given element.
- [SVGFEMorphologyElement.in1](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement/in1) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute of the given element.
- [SVGFEMorphologyElement.operator](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement/operator) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [operator](../web-svg/Web-SVG-Reference-Attribute-operator--f1c52a7908.md) attribute of the given element. It takes one of the `SVG_MORPHOLOGY_OPERATOR_*` constants defined on this interface.
- [SVGFEMorphologyElement.radiusX](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement/radiusX) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the X component of the [radius](../web-svg/Web-SVG-Reference-Attribute-radius--5bcb01ea91.md) attribute of the given element.
- [SVGFEMorphologyElement.radiusY](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement/radiusY) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the Y component of the [radius](../web-svg/Web-SVG-Reference-Attribute-radius--5bcb01ea91.md) attribute of the given element.
- [SVGFEMorphologyElement.result](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement/result) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) attribute of the given element.
- [SVGFEMorphologyElement.width](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement/width) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md) attribute of the given element.
- [SVGFEMorphologyElement.x](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement/x) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute of the given element.
- [SVGFEMorphologyElement.y](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement/y) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) attribute of the given element.

## Instance methods

_This interface does not provide any specific methods, but implements those of its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

## Static properties

- `SVG_MORPHOLOGY_OPERATOR_UNKNOWN` (0)
  - : The type is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_MORPHOLOGY_OPERATOR_ERODE` (1)
  - : Corresponds to the value `erode`.
- `SVG_MORPHOLOGY_OPERATOR_DILATE` (2)
  - : Corresponds to the value `dilate`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMorphologyElement)

## See also

- [feMorphology](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology)
