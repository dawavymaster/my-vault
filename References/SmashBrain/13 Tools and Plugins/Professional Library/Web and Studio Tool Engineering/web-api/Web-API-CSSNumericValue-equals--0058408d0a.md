---
title: 'MDN — CSSNumericValue: equals() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/equals
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cdab0cdd6c2fe64aa9d6bea1e00d0168f4789edd610e4aad3d4557f950481375
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 265
---

# MDN — CSSNumericValue: equals() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/equals) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssnumericvalue/equals/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssnumericvalue/equals/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CSSNumericValue.equals`

## Reference text

*[worker availability: see upstream page]*

The **`equals()`** method of the [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) interface returns `true` if every value passed to it is the same as the `CSSNumericValue`, and `false` otherwise.

The method compares how the values are written, not what they compute to. Single values, such as those represented by [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md), are the same when they have the same [value](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnitValue/value) and [unit](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnitValue/unit). Units aren't converted, so `CSS.in(1)` isn't the same as `CSS.cm(2.54)`, even though both are one inch long. Calculations, such as sums represented by [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md), are the same when they are the same kind of calculation and contain the same values in the same order. So `calc(1px + 2px)` isn't the same as `calc(2px + 1px)`, or as `3px`.

## Syntax

```js-nolint
equals()
equals(number1)
equals(number1, number2)
equals(number1, number2, /* …, */ numberN)
```

### Parameters

- `number1`, …, `numberN` *[optional]*
  - : Either a number or a [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md). A number is compared as a value without a unit, like one created with [`CSS.number()`](https://developer.mozilla.org/en-US/docs/Web/API/CSS/factory_functions_static).

### Return value

`true` if every value passed is the same as the `CSSNumericValue`, and `false` otherwise. If no values are passed, the method returns `true`.

### Exceptions

None.

## Examples

### Basic usage

Values with the same number and unit are the same, and so are sums of the same values in the same order:

```js
console.log(CSS.px(10).equals(CSS.px(10))); // true

const sum = new CSSMathSum(CSS.px(1), CSS.px(2));
console.log(sum.equals(new CSSMathSum(CSS.px(1), CSS.px(2)))); // true
```

Changing the order of the values in a sum, comparing a sum to its result, or writing the same length in a different unit, makes the values different:

```js
console.log(sum.equals(new CSSMathSum(CSS.px(2), CSS.px(1)))); // false
console.log(sum.equals(CSS.px(3))); // false
console.log(CSS.in(1).equals(CSS.cm(2.54))); // false
```

### Comparing several values

When several values are passed, the method returns `true` only if each of them is the same as the `CSSNumericValue`. A number is compared as a value without a unit:

```js
console.log(CSS.number(5).equals(5, CSS.number(5))); // true
console.log(CSS.px(10).equals(CSS.px(10), CSS.px(11))); // false
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/equals)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/equals)
