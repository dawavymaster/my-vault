---
title: MDN — SVGFEColorMatrixElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4c6e53142a7bb29dfb1367f449d2e6df1cefe3c3e6f67115dd09e2a48219e77e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — SVGFEColorMatrixElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [SVGFEColorMatrixElement: result property](Web-API-SVGFEColorMatrixElement-result--9c0bd218f0.md) · [SVGFEColorMatrixElement: x property](Web-API-SVGFEColorMatrixElement-x--02a52edfd4.md) · [SVGFEColorMatrixElement: y property](Web-API-SVGFEColorMatrixElement-y--a0c92ad2fb.md) · [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfecolormatrixelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfecolormatrixelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGFEColorMatrixElement`

## Reference text

The **`SVGFEColorMatrixElement`** interface corresponds to the [feColorMatrix](../web-svg/Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement)

## Instance properties

_This interface also inherits properties from its parent interface, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGFEColorMatrixElement.height](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/height) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) attribute of the given element.
- [SVGFEColorMatrixElement.in1](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/in1) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute of the given element.
- [SVGFEColorMatrixElement.result](Web-API-SVGFEColorMatrixElement-result--9c0bd218f0.md) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) attribute of the given element.
- [SVGFEColorMatrixElement.type](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/type) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [type](../web-svg/Web-SVG-Reference-Attribute-type--363e247f95.md) attribute of the given element. It takes one of the `SVG_FECOLORMATRIX_TYPE_*` constants defined on this interface.
- [SVGFEColorMatrixElement.values](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/values) *[read-only]*
  - : An [SVGAnimatedNumberList](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumberList) corresponding to the [values](../web-svg/Web-SVG-Reference-Attribute-values--1e05383ab9.md) attribute of the given element.
- [SVGFEColorMatrixElement.width](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/width) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md) attribute of the given element.
- [SVGFEColorMatrixElement.x](Web-API-SVGFEColorMatrixElement-x--02a52edfd4.md) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute of the given element.
- [SVGFEColorMatrixElement.y](Web-API-SVGFEColorMatrixElement-y--a0c92ad2fb.md) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) attribute of the given element.

## Instance methods

_This interface does not provide any specific methods, but implements those of its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)_.

## Static properties

- `SVG_FECOLORMATRIX_TYPE_UNKNOWN` (0)
  - : The type is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_FECOLORMATRIX_TYPE_MATRIX` (1)
  - : Corresponds to the value `matrix`.
- `SVG_FECOLORMATRIX_TYPE_SATURATE` (2)
  - : Corresponds to the value `saturate`.
- `SVG_FECOLORMATRIX_TYPE_HUEROTATE` (3)
  - : Corresponds to the value `hueRotate`.
- `SVG_FECOLORMATRIX_TYPE_LUMINANCETOALPHA` (4)
  - : Corresponds to the value `luminanceToAlpha`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement)

## See also

- [feColorMatrix](../web-svg/Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md)
