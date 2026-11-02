---
title: MDN — SVGComponentTransferFunctionElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGComponentTransferFunctionElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d0fc09558267f98386abdfd2d01a6d030498cd406a32f3910de9abacf667556
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 193
---

# MDN — SVGComponentTransferFunctionElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [offset](../web-svg/Web-SVG-Reference-Attribute-offset--ced454c88a.md) · [slope](../web-svg/Web-SVG-Reference-Attribute-slope--4ee6390927.md) · [type](../web-svg/Web-SVG-Reference-Attribute-type--363e247f95.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGComponentTransferFunctionElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgcomponenttransferfunctionelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgcomponenttransferfunctionelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGComponentTransferFunctionElement`

## Reference text

The **`SVGComponentTransferFunctionElement`** interface represents a base interface used by the component transfer function interfaces.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGComponentTransferFunctionElement)

## Instance properties

_This interface also inherits properties from its parent interface, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGComponentTransferFunctionElement.type](https://developer.mozilla.org/en-US/docs/Web/API/SVGComponentTransferFunctionElement/type) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [type](../web-svg/Web-SVG-Reference-Attribute-type--363e247f95.md) attribute of the given element. It takes one of the `SVG_FECOMPONENTTRANSFER_TYPE_*` constants defined on this interface.
- [SVGComponentTransferFunctionElement.tableValues](https://developer.mozilla.org/en-US/docs/Web/API/SVGComponentTransferFunctionElement/tableValues) *[read-only]*
  - : An [SVGAnimatedNumberList](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumberList) corresponding to the [tableValues](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/tableValues) attribute of the given element.
- [SVGComponentTransferFunctionElement.slope](https://developer.mozilla.org/en-US/docs/Web/API/SVGComponentTransferFunctionElement/slope) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [slope](../web-svg/Web-SVG-Reference-Attribute-slope--4ee6390927.md) attribute of the given element.
- [SVGComponentTransferFunctionElement.intercept](https://developer.mozilla.org/en-US/docs/Web/API/SVGComponentTransferFunctionElement/intercept) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [intercept](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/intercept) attribute of the given element.
- [SVGComponentTransferFunctionElement.amplitude](https://developer.mozilla.org/en-US/docs/Web/API/SVGComponentTransferFunctionElement/amplitude) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [amplitude](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/amplitude) attribute of the given element.
- [SVGComponentTransferFunctionElement.exponent](https://developer.mozilla.org/en-US/docs/Web/API/SVGComponentTransferFunctionElement/exponent) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [exponent](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/exponent) attribute of the given element.
- [SVGComponentTransferFunctionElement.offset](https://developer.mozilla.org/en-US/docs/Web/API/SVGComponentTransferFunctionElement/offset) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the [offset](../web-svg/Web-SVG-Reference-Attribute-offset--ced454c88a.md) attribute of the given element.

## Instance methods

_This interface does not provide any specific methods, but implements those of its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

## Static properties

- `SVG_FECOMPONENTTRANSFER_TYPE_UNKNOWN` (0)
  - : The type is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_FECOMPONENTTRANSFER_TYPE_IDENTITY` (1)
  - : Corresponds to the value `identity`.
- `SVG_FECOMPONENTTRANSFER_TYPE_TABLE` (2)
  - : Corresponds to the value `table`.
- `SVG_FECOMPONENTTRANSFER_TYPE_DISCRETE` (3)
  - : Corresponds to the value `discrete`.
- `SVG_FECOMPONENTTRANSFER_TYPE_LINEAR` (4)
  - : Corresponds to the value `linear`.
- `SVG_FECOMPONENTTRANSFER_TYPE_GAMMA` (5)
  - : Corresponds to the value `gamma`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGComponentTransferFunctionElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGComponentTransferFunctionElement)

## See also

- [SVGFEFuncAElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEFuncAElement)
- [SVGFEFuncBElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEFuncBElement)
- [SVGFEFuncGElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEFuncGElement)
- [SVGFEFuncRElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEFuncRElement)
