---
title: MDN — CSSMathInvert
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSMathInvert
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4f1b5fa943533f3c0932a78ca49610fc341751b040dbffd18d3dba0bd2a48ca3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 242
---

# MDN — CSSMathInvert

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSMathNegate](Web-API-CSSMathNegate--8dda015f0c.md) · [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md) · [CSSMathValue](Web-API-CSSMathValue--106e03b669.md) · [CSSMathValue: operator property](Web-API-CSSMathValue-operator--893cc6324a.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathInvert) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathinvert/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathinvert/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSMathInvert`

## Reference text

*[worker availability: see upstream page]*

The **`CSSMathInvert`** interface of the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) represents the inverse (reciprocal) of a [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathInvert)

## Constructor

- [CSSMathInvert()](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathInvert/CSSMathInvert)
  - : Creates a new `CSSMathInvert` object.

## Instance properties

_Also inherits properties from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

- [CSSMathInvert.value](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathInvert/value) *[read-only]*
  - : Returns a [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) object containing the value being inverted.

## Static methods

_Also inherits methods from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

## Instance methods

_Also inherits methods from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

## Description

When you divide one [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) by another using [div()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/div), if the divisor is a plain number, it can immediately be scaled into a value of the original type.

If the divisor is a different type, the result can't be resolved to a single object.
In this case, the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) represents the divisor as a `CSSMathInvert`.

Generally you won't construct a `CSSMathInvert` directly.
It's produced when `div()` is called with a divisor that isn't a plain number: the result is a [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md), and `CSSMathInvert` is the operand holding that divisor — found by walking the product's operands, or by checking [CSSMathValue.operator](Web-API-CSSMathValue-operator--893cc6324a.md) for the string `"invert"`.

`CSSMathInvert` serializes using CSS [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md) syntax, as `calc(1 / <value>)`.

## Examples

### Constructing a CSSMathInvert with a non-number divisor

This example shows how you can use [div()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/div) with a divisor that isn't a plain number to get a [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md) that has a `CSSMathInvert` as one of its operands.
The value and serialization of that operand are also logged.

```js
const product = CSS.px(200).div(CSS.percent(4));

console.log(product.constructor.name); // "CSSMathProduct"
console.log(product.values[1].constructor.name); // "CSSMathInvert"
console.log(product.values[1].value); // CSSUnitValue {value: 4, unit: "percent"}
console.log(product.toString()); // "calc(200px / 4%)"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathInvert)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathInvert)

## See also

- [div()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/div)
- [CSSMathNegate](Web-API-CSSMathNegate--8dda015f0c.md)
- [CSSMathValue.operator](Web-API-CSSMathValue-operator--893cc6324a.md)
