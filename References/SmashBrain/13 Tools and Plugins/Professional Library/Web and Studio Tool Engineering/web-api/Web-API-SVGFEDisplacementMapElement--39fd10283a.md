---
title: MDN — SVGFEDisplacementMapElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0905037d561562e246b6559b287edb6ce79b04072ee856b5a244d4ee59c8ff4a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 217
---

# MDN — SVGFEDisplacementMapElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) · [in2](../web-svg/Web-SVG-Reference-Attribute-in2--c9059480d9.md) · [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) · [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfedisplacementmapelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfedisplacementmapelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGFEDisplacementMapElement`

## Reference text

The **`SVGFEDisplacementMapElement`** interface corresponds to the [feDisplacementMap](../web-svg/Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement)

## Instance properties

_This interface also inherits properties from its parent interface, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGFEDisplacementMapElement.height](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement/height) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) attribute of the given element.
- [SVGFEDisplacementMapElement.in1](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement/in1) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute of the given element.
- [SVGFEDisplacementMapElement.in2](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement/in2) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [in2](../web-svg/Web-SVG-Reference-Attribute-in2--c9059480d9.md) attribute of the given element.
- [SVGFEDisplacementMapElement.result](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement/result) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) attribute of the given element.
- [SVGFEDisplacementMapElement.scale](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement/scale) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [scale](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/scale) attribute of the given element.
- [SVGFEDisplacementMapElement.width](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement/width) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md) attribute of the given element.
- [SVGFEDisplacementMapElement.x](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement/x) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute of the given element.
- [SVGFEDisplacementMapElement.xChannelSelector](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement/xChannelSelector) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [xChannelSelector](../web-svg/Web-SVG-Reference-Attribute-xChannelSelector--1059ba37f6.md) attribute of the given element. It takes one of the `SVG_CHANNEL_*` constants defined on this interface.
- [SVGFEDisplacementMapElement.y](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement/y) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) attribute of the given element.
- [SVGFEDisplacementMapElement.yChannelSelector](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement/yChannelSelector) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [yChannelSelector](../web-svg/Web-SVG-Reference-Attribute-yChannelSelector--4264c93ffd.md) attribute of the given element. It takes one of the `SVG_CHANNEL_*` constants defined on this interface.

## Instance methods

_This interface does not provide any specific methods, but implements those of its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

## Static properties

- `SVG_CHANNEL_UNKNOWN` (0)
  - : The type is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_CHANNEL_R` (1)
  - : Corresponds to the value `R`.
- `SVG_CHANNEL_G` (2)
  - : Corresponds to the value `G`.
- `SVG_CHANNEL_B` (3)
  - : Corresponds to the value `B`.
- `SVG_CHANNEL_A` (4)
  - : Corresponds to the value `A`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDisplacementMapElement)

## See also

- [feDisplacementMap](../web-svg/Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md)
