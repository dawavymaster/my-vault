---
title: 'MDN — CSSMathProduct: CSSMathProduct() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct/CSSMathProduct
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 95ad396e5364a92c72d446942996d8ca9745d5460a6153d0432a85c9a4dd556f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 238
upstream_status:
- experimental
---

# MDN — CSSMathProduct: CSSMathProduct() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct/CSSMathProduct) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathproduct/cssmathproduct/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssmathproduct/cssmathproduct/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.CSSMathProduct.CSSMathProduct`

## Reference text

*[worker availability: see upstream page]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct/CSSMathProduct)

The **`CSSMathProduct()`** constructor creates a new [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md) object representing the product of the arguments passed into it.

Numeric arguments are wrapped into [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md) objects with a unit of `"number"`.
All arguments are stored as separate items in its [values](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct/values) property.

## Syntax

```js-nolint
new CSSMathProduct(arg1)
new CSSMathProduct(arg1, arg2)
new CSSMathProduct(arg1, arg2, /* …, */ argN)
```

### Parameters

- `arg1`, …, `argN`
  - : One or more numbers or [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) objects.

### Exceptions

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if no arguments are passed.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the types of `arg1`, …, `argN` can't be combined into a product.
    This is rare: multiplying values of different units (a length by a time, for example) is allowed and produces a compound type.

## Examples

### Basic usage

The following code creates a `CSSMathProduct` instance from two values, then reads back its `operator` and `values` properties.

```js
const product = new CSSMathProduct(CSS.px(10), CSS.percent(50));

console.log(product.constructor.name); // "CSSMathProduct"
console.log(product.operator); // 'product'
console.log(product.values); // CSSNumericArray {0: CSSUnitValue, 1: CSSUnitValue, length: 2}
console.log(product.values[0]); // CSSUnitValue {value: 10, unit: "px"}
```

### Empty arguments

The constructor throws a `SyntaxError` if called with no arguments.

```js
try {
  new CSSMathProduct();
} catch (e) {
  console.log(e instanceof DOMException); // true
  console.log(e.name); // "SyntaxError"
}
```

### Handling incompatible percentages

Multiplying a length by a time produces a valid (if unusual) compound type — unlike addition, multiplication doesn't require its arguments to share a dimension.

```js
const compound = new CSSMathProduct(CSS.px(10), CSS.s(2));

console.log(compound.constructor.name); // "CSSMathProduct"
console.log(compound.toString()); // "calc(10px * 2s)"
```

A `TypeError` can occur in the more contrived case where two or more arguments are themselves composite values that each mix a percentage with a different unit, and the product can't resolve them to a compatible type.
In the following code, `percentageLength` mixes a percentage with a length (so its percentage resolves to `"length"`), and `percentageAngle` mixes a percentage with an angle (so its percentage resolves to `"angle"`).
Multiplying them fails, because their percentages can't be resolved to a common type.

```js
const percentageLength = CSS.percent(50).add(CSS.px(10)); // percentage resolves to "length"
const percentageAngle = CSS.percent(50).add(CSS.deg(10)); // percentage resolves to "angle"

try {
  new CSSMathProduct(percentageLength, percentageAngle);
} catch (e) {
  console.log(e instanceof TypeError); // true
  console.log(e.message);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct/CSSMathProduct)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathProduct/CSSMathProduct)
