---
title: MDN — Number.prototype.toExponential()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/toExponential
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1fe7b0cc792cfa0131ccd2f2b0412152e02ec644e4322db178dade0a474d307b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 227
---

# MDN — Number.prototype.toExponential()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Number.prototype.toFixed()](Web-JavaScript-Reference-Global_Objects-Number-toFixed--93590a3224.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/toExponential) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/toexponential/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/toexponential/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Number.toExponential`

## Reference text

The **`toExponential()`** method of [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) values returns a string representing
this number in exponential notation.

[MDN InteractiveExample — JavaScript Demo: Number.prototype.toExponential()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/toExponential)

```js interactive-example
function expo(x, f) {
  return Number.parseFloat(x).toExponential(f);
}

console.log(expo(123456, 2));
// Expected output: "1.23e+5"

console.log(expo("123456"));
// Expected output: "1.23456e+5"

console.log(expo("oink"));
// Expected output: "NaN"
```

## Syntax

```js-nolint
toExponential()
toExponential(fractionDigits)
```

### Parameters

- `fractionDigits` *[optional]*
  - : Optional. An integer specifying the number of digits after the decimal point.
    Defaults to as many digits as necessary to specify the number.

### Return value

A string representing the given [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) object in exponential notation
with one digit before the decimal point, rounded to
`fractionDigits` digits after the decimal point.

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if `fractionDigits` is not between `0` and `100` (inclusive).
- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if this method is invoked on an object that is not a [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md).

## Description

If the `fractionDigits` argument is omitted, the number of digits
after the decimal point defaults to the number of digits necessary to represent the
value uniquely.

If you use the `toExponential()` method for a numeric literal and the
numeric literal has no exponent and no decimal point, leave whitespace(s) before the dot
that precedes the method call to prevent the dot from being interpreted as a decimal
point.

If a number has more digits than requested by the
`fractionDigits` parameter, the number is rounded to the nearest
number represented by `fractionDigits` digits. See the discussion
of rounding in the description of the [toFixed()](Web-JavaScript-Reference-Global_Objects-Number-toFixed--93590a3224.md) method, which also applies to `toExponential()`.

## Examples

### Using toExponential

```js
const numObj = 77.1234;

console.log(numObj.toExponential()); // 7.71234e+1
console.log(numObj.toExponential(4)); // 7.7123e+1
console.log(numObj.toExponential(2)); // 7.71e+1
console.log((77.1234).toExponential()); // 7.71234e+1
console.log((77).toExponential()); // 7.7e+1
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/toExponential)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/toExponential)

## See also

- [Polyfill of `Number.prototype.toExponential` with many bug fixes in `core-js`](https://github.com/zloirock/core-js#ecmascript-number)
- [es-shims polyfill of `Number.prototype.toExponential`](https://www.npmjs.com/package/number.prototype.toexponential)
- [Number.prototype.toFixed()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/prototype/toFixed)
- [Number.prototype.toPrecision()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/prototype/toPrecision)
- [Number.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/prototype/toString)
