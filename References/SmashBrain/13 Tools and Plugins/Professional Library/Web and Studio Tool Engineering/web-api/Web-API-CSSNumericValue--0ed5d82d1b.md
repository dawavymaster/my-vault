---
title: MDN — CSSNumericValue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a0ee8f4d0fc1e34f060a4ba57bed02345d68bf38ea09e05d2ce1a43d2ef32556
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — CSSNumericValue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSImageValue](Web-API-CSSImageValue--1c55720565.md) · [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md) · [CSSMathClamp](Web-API-CSSMathClamp--56b53ae4dc.md) · [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md) · [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md) · [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssnumericvalue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssnumericvalue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSNumericValue`

## Reference text

*[worker availability: see upstream page]*

The **`CSSNumericValue`** interface of the [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) represents operations that all numeric values can perform.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue)

## Instance properties

None.

## Static methods

- [CSSNumericValue.parse](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/parse_static)
  - : Allows a `CSSNumericValue` to be constructed directly from a string containing CSS.

## Instance methods

- [CSSNumericValue.add](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/add)
  - : Adds a supplied number to the `CSSNumericValue`.
- [CSSNumericValue.sub](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/sub)
  - : Subtracts a supplied number from the `CSSNumericValue`.
- [CSSNumericValue.mul](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/mul)
  - : Multiplies the `CSSNumericValue` by the supplied value.
- [CSSNumericValue.div](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/div)
  - : Divides the `CSSNumericValue` by the supplied value.
- [CSSNumericValue.min](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/min)
  - : Returns the minimum value passed
- [CSSNumericValue.max](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/max)
  - : Returns the maximum value passed
- [CSSNumericValue.equals](Web-API-CSSNumericValue-equals--0058408d0a.md)
  - : Returns `true` if every value passed is the same as the `CSSNumericValue`, written with the same values and units, and `false` otherwise.
- [CSSNumericValue.to](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/to)
  - : Converts `value` into another one with the specified _unit._
- [CSSNumericValue.toSum](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/toSum)
  - : Converts an existing `CSSNumericValue` into a [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md) object with values of a specified unit.
- [CSSNumericValue.type](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/type)
  - : Returns the type of `CSSNumericValue`, one of `angle`, `flex`, `frequency`, `length`, `resolution`, `percent`, `percentHint`, or `time`.

## Interfaces based on CSSNumericValue

- [CSSMathClamp](Web-API-CSSMathClamp--56b53ae4dc.md)
- [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md)
- [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md)
- [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md)
- [CSSMathNegate](Web-API-CSSMathNegate--8dda015f0c.md)
- [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md)
- [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md)
- [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)
- [CSSNumericArray](Web-API-CSSNumericArray--2150ed415d.md)
- [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue)

## See also

- [CSSImageValue](Web-API-CSSImageValue--1c55720565.md)
- [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md)
- [CSSPositionValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionValue)
- [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md)
- [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md)
