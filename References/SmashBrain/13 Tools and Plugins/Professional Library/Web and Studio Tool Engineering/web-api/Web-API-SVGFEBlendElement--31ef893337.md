---
title: MDN — SVGFEBlendElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 65dcd7523eb34959f685ac0528221e5b369825506b22787b87ef689804c3b21b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — SVGFEBlendElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [SVGFEBlendElement: y property](Web-API-SVGFEBlendElement-y--a4064f8f0e.md) · [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) · [in2](../web-svg/Web-SVG-Reference-Attribute-in2--c9059480d9.md) · [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeblendelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeblendelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGFEBlendElement`

## Reference text

The **`SVGFEBlendElement`** interface corresponds to the [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement)

## Instance properties

_This interface also inherits properties from its parent interface, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGFEBlendElement.height](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement/height) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) attribute of the given element.
- [SVGFEBlendElement.in1](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement/in1) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute of the given element.
- [SVGFEBlendElement.in2](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement/in2) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [in2](../web-svg/Web-SVG-Reference-Attribute-in2--c9059480d9.md) attribute of the given element.
- [SVGFEBlendElement.mode](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement/mode) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [mode](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/mode) attribute of the given element. It takes one of the `SVG_FEBLEND_MODE_*` constants defined on this interface.
- [SVGFEBlendElement.result](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement/result) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) attribute of the given element.
- [SVGFEBlendElement.width](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement/width) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md) attribute of the given element.
- [SVGFEBlendElement.x](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement/x) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute of the given element.
- [SVGFEBlendElement.y](Web-API-SVGFEBlendElement-y--a4064f8f0e.md) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) attribute of the given element.

## Instance methods

_This interface does not provide any specific methods, but implements those of its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

## Static properties

- `SVG_FEBLEND_MODE_UNKNOWN` (0)
  - : The type is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_FEBLEND_MODE_NORMAL` (1)
  - : Corresponds to the value `normal`.
- `SVG_FEBLEND_MODE_MULTIPLY` (2)
  - : Corresponds to the value `multiply`.
- `SVG_FEBLEND_MODE_SCREEN` (3)
  - : Corresponds to the value `screen`.
- `SVG_FEBLEND_MODE_DARKEN` (4)
  - : Corresponds to the value `darken`.
- `SVG_FEBLEND_MODE_LIGHTEN` (5)
  - : Corresponds to the value `lighten`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement)

## See also

- [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend)
