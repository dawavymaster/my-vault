---
title: MDN — SVGFEConvolveMatrixElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a640f84c355364a525904938312a9c9a1beddb0569bea2b7699d9510dbb3d3ce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 261
---

# MDN — SVGFEConvolveMatrixElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [SVGFEConvolveMatrixElement: result property](Web-API-SVGFEConvolveMatrixElement-result--15e227b8c8.md) · [SVGFEConvolveMatrixElement: x property](Web-API-SVGFEConvolveMatrixElement-x--661f1ff0fe.md) · [SVGFEConvolveMatrixElement: y property](Web-API-SVGFEConvolveMatrixElement-y--cb16b870fb.md) · [edgeMode](../web-svg/Web-SVG-Reference-Attribute-edgeMode--e97f7f0ff0.md) · [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeconvolvematrixelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeconvolvematrixelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGFEConvolveMatrixElement`

## Reference text

The **`SVGFEConvolveMatrixElement`** interface corresponds to the [feConvolveMatrix](../web-svg/Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement)

## Instance properties

_This interface also inherits properties from its parent interface, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGFEConvolveMatrixElement.bias](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/bias) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [bias](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/bias) attribute of the given element.
- [SVGFEConvolveMatrixElement.divisor](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/divisor) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [divisor](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/divisor) attribute of the given element.
- [SVGFEConvolveMatrixElement.edgeMode](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/edgeMode) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [edgeMode](../web-svg/Web-SVG-Reference-Attribute-edgeMode--e97f7f0ff0.md) attribute of the given element. Takes one of the `SVG_EDGEMODE_*` constants defined on this interface.
- [SVGFEConvolveMatrixElement.height](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/height) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) attribute of the given element.
- [SVGFEConvolveMatrixElement.in1](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/in1) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute of the given element.
- [SVGFEConvolveMatrixElement.kernelMatrix](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/kernelMatrix) *[read-only]*
  - : An [SVGAnimatedNumberList](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumberList) corresponding to the [kernelMatrix](../web-svg/Web-SVG-Reference-Attribute-kernelMatrix--0cca34decf.md) attribute of the given element.
- [SVGFEConvolveMatrixElement.kernelUnitLengthX](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/kernelUnitLengthX) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [kernelUnitLength](../web-svg/Web-SVG-Reference-Attribute-kernelUnitLength--7b73a6ab01.md) attribute of the given element.
- [SVGFEConvolveMatrixElement.kernelUnitLengthY](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/kernelUnitLengthY) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [kernelUnitLength](../web-svg/Web-SVG-Reference-Attribute-kernelUnitLength--7b73a6ab01.md) attribute of the given element.
- [SVGFEConvolveMatrixElement.orderX](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/orderX) *[read-only]*
  - : An [SVGAnimatedInteger](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedInteger) corresponding to the [order](../web-svg/Web-SVG-Reference-Attribute-order--7ba1274fb5.md) attribute of the given element.
- [SVGFEConvolveMatrixElement.orderY](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/orderY) *[read-only]*
  - : An [SVGAnimatedInteger](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedInteger) corresponding to the [order](../web-svg/Web-SVG-Reference-Attribute-order--7ba1274fb5.md) attribute of the given element.
- [SVGFEConvolveMatrixElement.preserveAlpha](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/preserveAlpha) *[read-only]*
  - : An [SVGAnimatedBoolean](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedBoolean) corresponding to the [preserveAlpha](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/preserveAlpha) attribute of the given element.
- [SVGFEConvolveMatrixElement.result](Web-API-SVGFEConvolveMatrixElement-result--15e227b8c8.md) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) attribute of the given element.
- [SVGFEConvolveMatrixElement.targetX](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/targetX) *[read-only]*
  - : An [SVGAnimatedInteger](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedInteger) corresponding to the [targetX](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/targetX) attribute of the given element.
- [SVGFEConvolveMatrixElement.targetY](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/targetY) *[read-only]*
  - : An [SVGAnimatedInteger](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedInteger) corresponding to the [targetY](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/targetY) attribute of the given element.
- [SVGFEConvolveMatrixElement.width](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/width) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md) attribute of the given element.
- [SVGFEConvolveMatrixElement.x](Web-API-SVGFEConvolveMatrixElement-x--661f1ff0fe.md) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute of the given element.
- [SVGFEConvolveMatrixElement.y](Web-API-SVGFEConvolveMatrixElement-y--cb16b870fb.md) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) attribute of the given element.

## Instance methods

_This interface does not provide any specific methods, but implements those of its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

## Static properties

- `SVG_EDGEMODE_UNKNOWN` (0)
  - : The type is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_EDGEMODE_DUPLICATE` (1)
  - : Corresponds to the value `duplicate`.
- `SVG_EDGEMODE_WRAP` (2)
  - : Corresponds to the value `wrap`.
- `SVG_EDGEMODE_NONE` (3)
  - : Corresponds to the value `none`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement)

## See also

- [feConvolveMatrix](../web-svg/Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md)
