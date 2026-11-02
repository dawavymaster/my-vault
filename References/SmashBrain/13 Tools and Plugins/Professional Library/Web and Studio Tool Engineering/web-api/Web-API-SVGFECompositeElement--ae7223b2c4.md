---
title: MDN — SVGFECompositeElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 345294d9a5bff013672413d066488fa425edc933c4468d748db1d68299c5dc92
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 227
---

# MDN — SVGFECompositeElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) · [in2](../web-svg/Web-SVG-Reference-Attribute-in2--c9059480d9.md) · [operator](../web-svg/Web-SVG-Reference-Attribute-operator--f1c52a7908.md) · [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfecompositeelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfecompositeelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGFECompositeElement`

## Reference text

The **`SVGFECompositeElement`** interface corresponds to the [feComposite](../web-svg/Web-SVG-Reference-Element-feComposite--dadac4b47f.md) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement)

## Instance properties

_This interface also inherits properties from its parent interface, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGFECompositeElement.height](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement/height) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) attribute of the given element.
- [SVGFECompositeElement.in1](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement/in1) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute of the given element.
- [SVGFECompositeElement.in2](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement/in2) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [in2](../web-svg/Web-SVG-Reference-Attribute-in2--c9059480d9.md) attribute of the given element.
- [SVGFECompositeElement.operator](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement/operator) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [operator](../web-svg/Web-SVG-Reference-Attribute-operator--f1c52a7908.md) attribute of the given element.
- [SVGFECompositeElement.k1](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement/k1) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [k1](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k1) attribute of the given element.
- [SVGFECompositeElement.k2](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement/k2) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [k2](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k2) attribute of the given element.
- [SVGFECompositeElement.k3](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement/k3) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [k3](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k3) attribute of the given element.
- [SVGFECompositeElement.k4](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement/k4) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [k4](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k4) attribute of the given element.
- [SVGFECompositeElement.result](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement/result) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) attribute of the given element.
- [SVGFECompositeElement.width](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement/width) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md) attribute of the given element.
- [SVGFECompositeElement.x](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement/x) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute of the given element.
- [SVGFECompositeElement.y](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement/y) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) attribute of the given element.

## Instance methods

_This interface does not provide any specific methods, but implements those of its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

## Static properties

- `SVG_FECOMPOSITE_OPERATOR_UNKNOWN` (0)
  - : The type is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_FECOMPOSITE_OPERATOR_OVER` (1)
  - : Corresponds to the value `over`.
- `SVG_FECOMPOSITE_OPERATOR_IN` (2)
  - : Corresponds to the value `in`.
- `SVG_FECOMPOSITE_OPERATOR_OUT` (3)
  - : Corresponds to the value `out`.
- `SVG_FECOMPOSITE_OPERATOR_ATOP` (4)
  - : Corresponds to the value `atop`.
- `SVG_FECOMPOSITE_OPERATOR_XOR` (5)
  - : Corresponds to the value `xor`.
- `SVG_FECOMPOSITE_OPERATOR_ARITHMETIC` (6)
  - : Corresponds to the value `arithmetic`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFECompositeElement)

## See also

- [feComposite](../web-svg/Web-SVG-Reference-Element-feComposite--dadac4b47f.md)
