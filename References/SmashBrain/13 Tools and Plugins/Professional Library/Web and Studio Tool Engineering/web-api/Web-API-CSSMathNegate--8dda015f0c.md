---
title: MDN — CSSMathNegate
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSMathNegate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0d0f583196d64c7adcf6ff6f1e5b48df495460ffec7a52b48ef268d5ade08a24
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 388
---

# MDN — CSSMathNegate

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSMathClamp](Web-API-CSSMathClamp--56b53ae4dc.md) · [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md) · [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md) · [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md) · [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md) · [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathNegate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathnegate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathnegate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSMathNegate`

## Reference text

*[worker availability: see upstream page]*

The **`CSSMathNegate`** interface of the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) represents the negation of a [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathNegate)

## Constructor

- [CSSMathNegate()](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathNegate/CSSMathNegate)
  - : Creates a new `CSSMathNegate` object.

## Instance properties

_Also inherits properties from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

- [CSSMathNegate.value](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathNegate/value) *[read-only]*
  - : Returns a [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) object.

## Static methods

_Also inherits methods from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

## Instance methods

_Also inherits methods from its parent interface, [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)._

## Description

`CSSMathNegate` corresponds to applying unary minus to a numeric value (`x` becomes `-x`).

Generally you won't construct a `CSSMathNegate` directly.
It's produced by the internal negation step that [sub()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/sub) applies to its arguments before adding them: negating a [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md), [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md), [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md), [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md), [CSSMathClamp](Web-API-CSSMathClamp--56b53ae4dc.md), or [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md) wraps it in a `CSSMathNegate`.
Negating a plain [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md) (a length, percentage, etc.) instead flips the sign of its `value` directly, so subtracting simple values doesn't normally produce a `CSSMathNegate`.

A `CSSMathNegate` can also appear when reading a computed value: for example, [get()](Web-API-StylePropertyMapReadOnly-get--679165a657.md) on a property set with a [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md) expression that subtracts a value returns a [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md) whose operands may include a `CSSMathNegate`.
You can identify it by checking the [operator](Web-API-CSSMathValue-operator--893cc6324a.md) property for the string `"negate"`.

`CSSMathNegate` serializes using CSS [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md) syntax, as `calc(-<value>)`.

## Examples

### Basic usage

The following code creates a `CSSMathNegate` object from a length, then logs the constructor name, `value`, and the object's serialization (from [toString()](Web-API-CSSStyleValue-toString--f2bfcdb89d.md)).

```js
const negated = new CSSMathNegate(CSS.px(10));

console.log(negated.constructor.name); // "CSSMathNegate"
console.log(negated.value); // CSSUnitValue {value: 10, unit: "px"}
console.log(negated.toString()); // "calc(-10px)"
```

Note that if a plain number is passed to `arg`, the `value` is rectified to a [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md) with unit `"number"`:

```js
const negatedNumber = new CSSMathNegate(4);

console.log(negatedNumber.value); // CSSUnitValue {value: 4, unit: "number"}
console.log(negatedNumber.toString()); // "calc(-4)"
```

### Subtracting a composite value

[sub()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/sub) produces a `CSSMathNegate` when the value being subtracted is itself a composite value, such as a `CSSMathSum` (rather than a plain [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md)).

This is demonstrated by the following code.
The `px` and `percent` can't be combined into a single value without knowing the containing block size, so the value of `composite` is represented as a `CSSMathSum`.
When this value is subtracted, the value of `composite` is wrapped in a `CSSMathNegate`.

```js
const composite = CSS.px(10).add(CSS.percent(5)); // CSSMathSum: calc(10px + 5%)
const result = CSS.px(100).sub(composite);

console.log(result.constructor.name); // "CSSMathSum"
console.log(result.values[1].constructor.name); // "CSSMathNegate"
console.log(result.values[1].value); // CSSMathSum {values: CSSNumericArray, operator: "sum"}
console.log(result.toString()); // "calc(100px - (10px + 5%))"
```

### Parsing `calc()`

A `CSSMathNegate` can also be created when using [CSSStyleValue.parse()](Web-API-CSSStyleValue-parse_static--6598633f48.md) to parse a [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md) expression that can't be resolved to a single value.

For example, in the following code [CSSStyleValue.parse()](Web-API-CSSStyleValue-parse_static--6598633f48.md) parses a value for the `width` property that subtracts a length from a percentage (which can't be combined until layout).
The result is a [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md) where the first value in the array is a `CSSUnitValue`, and the second value is a `CSSMathNegate` object representing negation of the second operand passed to the `calc()` function.

```js
const width = CSSStyleValue.parse("width", "calc(50% - 10px)");

console.log(width.constructor.name); // "CSSMathSum"
console.log(width.values[0]); // CSSUnitValue {value: 50, unit: 'percent'}
console.log(width.values[1]); // CSSMathNegate {value: CSSUnitValue, operator: 'negate'}
console.log(width.values[1].value); // CSSUnitValue {value: 10, unit: "px"}

console.log(width.toString()); // "calc(50% - 10px)"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathNegate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathNegate)

## See also

- [sub()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/sub)
- [CSSStyleValue.parse()](Web-API-CSSStyleValue-parse_static--6598633f48.md)
- [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md)
- [CSSMathValue.operator](Web-API-CSSMathValue-operator--893cc6324a.md)
