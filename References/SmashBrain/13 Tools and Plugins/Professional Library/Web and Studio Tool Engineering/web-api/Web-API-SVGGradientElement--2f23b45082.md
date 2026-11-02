---
title: MDN — SVGGradientElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGGradientElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d215b4b8f66e124bc6a8ea272880b6e00088a03460e5b98ec735e4d8bc138610
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — SVGGradientElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [gradientTransform](../web-svg/Web-SVG-Reference-Attribute-gradientTransform--bc96e43137.md) · [gradientUnits](../web-svg/Web-SVG-Reference-Attribute-gradientUnits--dbaeefe62e.md) · [href](../web-svg/Web-SVG-Reference-Attribute-href--2c62bf6c53.md) · [spreadMethod](../web-svg/Web-SVG-Reference-Attribute-spreadMethod--58abbd069f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGGradientElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svggradientelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svggradientelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGGradientElement`

## Reference text

The **`SVGGradient`** interface is a base interface used by [SVGLinearGradientElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGLinearGradientElement) and [SVGRadialGradientElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGRadialGradientElement).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGGradientElement)

## Instance properties

_This interface also inherits properties from its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGGradientElement.href](https://developer.mozilla.org/en-US/docs/Web/API/SVGGradientElement/href) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [href](../web-svg/Web-SVG-Reference-Attribute-href--2c62bf6c53.md) or [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) attribute of the given element.
- [SVGGradientElement.gradientUnits](https://developer.mozilla.org/en-US/docs/Web/API/SVGGradientElement/gradientUnits) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [gradientUnits](../web-svg/Web-SVG-Reference-Attribute-gradientUnits--dbaeefe62e.md) attribute on the given element. This property takes one of the constants defined in [SVGUnitTypes](https://developer.mozilla.org/en-US/docs/Web/API/SVGUnitTypes).
- [SVGGradientElement.gradientTransform](https://developer.mozilla.org/en-US/docs/Web/API/SVGGradientElement/gradientTransform) *[read-only]*
  - : An [SVGAnimatedTransformList](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedTransformList) corresponding to the [gradientTransform](../web-svg/Web-SVG-Reference-Attribute-gradientTransform--bc96e43137.md) attribute on the given element.
- [SVGGradientElement.spreadMethod](https://developer.mozilla.org/en-US/docs/Web/API/SVGGradientElement/spreadMethod) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [spreadMethod](../web-svg/Web-SVG-Reference-Attribute-spreadMethod--58abbd069f.md) attribute on the given element. One of the spread method types defined on this interface.

## Instance methods

_This interface does not provide any specific methods, but implements those of its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

## Static properties

- `SVG_SPREADMETHOD_UNKNOWN` (0)
  - : The type is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_SPREADMETHOD_PAD` (1)
  - : Corresponds to value `pad`.
- `SVG_SPREADMETHOD_REFLECT` (2)
  - : Corresponds to value `reflect`.
- `SVG_SPREADMETHOD_REPEAT` (3)
  - : Corresponds to value `repeat`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGGradientElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGGradientElement)
