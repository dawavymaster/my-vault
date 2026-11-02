---
title: MDN — CSSNumericArray
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericArray
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bcf48c154ba65a42e777d063830df8d804cfca6590179aba4407be665fcfa06f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — CSSNumericArray

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md) · [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md) · [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md) · [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericArray) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssnumericarray/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssnumericarray/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSNumericArray`

## Reference text

*[worker availability: see upstream page]*

The **`CSSNumericArray`** interface of the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) represents an iterable of [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)-based objects.

An object of this type is used to represent the operands of a mathematical operation in the `values` property of [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md), [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md), [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md), and [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md).

The items can be accessed by index (`array[0]`), and as an iterable it can be used with a [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) loop or the spread syntax.

## Instance properties

- [CSSNumericArray.length](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericArray/length) *[read-only]*
  - : Returns the number of items in the object.

## Instance methods

- [CSSNumericArray.entries()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericArray/entries)
  - : Returns a new _array iterator_ that yields `[index, value]` pairs for each item in the object.
- [CSSNumericArray.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericArray/forEach)
  - : Executes a provided function once for each item in the object.
- [CSSNumericArray.keys()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericArray/keys)
  - : Returns a new _array iterator_ that yields the index of each item in the object.
- [CSSNumericArray.values()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericArray/values)
  - : Returns a new _array iterator_ that yields each item in the object.

## Examples

### Reading the terms of a `CSSMathSum`

The `values` property of a [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md) is a `CSSNumericArray` containing the terms of the sum.
This example creates a `CSSMathSum`, then reads its `values` via `length`, indexed access, and iteration.

```js
const sum = new CSSMathSum(CSS.px(10), CSS.em(5), CSS.percent(50));
const values = sum.values;

console.log(values.length); // 3
console.log(values[0]); // CSSUnitValue {value: 10, unit: "px"}

for (const value of values) {
  console.log(value.toString());
}
// "10px"
// "5em"
// "50%"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericArray)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericArray)

## See also

- [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md)
- [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md)
- [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md)
- [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md)
- [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)
- [Using the CSS Typed OM](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
