---
title: MDN — Math.f16round()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/f16round
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cf7779dadbb5cec611487ef07110a982e6be1b6ec8fad098ffbd5842434c1cae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — Math.f16round()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Float16Array](Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md) · [Math.fround()](Web-JavaScript-Reference-Global_Objects-Math-fround--b6e69828e6.md) · [Math.round()](Web-JavaScript-Reference-Global_Objects-Math-round--4b05bd0ea4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/f16round) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/math/f16round/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/math/f16round/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Math.f16round`

## Reference text

The **`Math.f16round()`** static method returns the nearest [16-bit half precision](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) float representation of a number.

[MDN InteractiveExample — JavaScript Demo: Math.f16round()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/f16round)

```js interactive-example
console.log(Math.f16round(5.5));
// Expected output: 5.5

console.log(Math.f16round(5.05));
// Expected output: 5.05078125

console.log(Math.f16round(5));
// Expected output: 5

console.log(Math.f16round(-5.05));
// Expected output: -5.05078125
```

## Syntax

```js-nolint
Math.f16round(doubleFloat)
```

### Parameters

- `doubleFloat`
  - : A number.

### Return value

The nearest [16-bit half precision](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) float representation of `doubleFloat`.

## Description

`Math.f16round` is the 16-bit counterpart of [Math.fround()](Web-JavaScript-Reference-Global_Objects-Math-fround--b6e69828e6.md). It is intended to smooth some rough edges when interacting with float16 numbers, such as when reading from a [Float16Array](Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md). Internally, JavaScript continues to treat the number as a 64-bit float, it just performs a "round to even" on the 10th bit of the mantissa, and sets all following mantissa bits to `0`. If the number is outside the range of a 16-bit float, [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity) or `-Infinity` is returned.

Because `f16round()` is a static method of `Math`, you always use it as `Math.f16round()`, rather than as a method of a `Math` object you created (`Math` is not a constructor).

## Examples

### Using Math.f16round()

The number 1.5 can be precisely represented in the binary numeral system, and is identical in 16-bit and 64-bit:

```js
Math.f16round(1.5); // 1.5
Math.f16round(1.5) === 1.5; // true
```

However, the number 1.337 cannot be precisely represented in the binary numeral system, so it differs in 16-bit and 64-bit:

```js
Math.f16round(1.337); // 1.3369140625
Math.f16round(1.337) === 1.337; // false
```

100000 is too big for a 16-bit float, so `Infinity` is returned:

```js
Math.f16round(100000); // Infinity
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/f16round)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/f16round)

## See also

- [Polyfill of `Math.f16round` in `core-js`](https://github.com/zloirock/core-js#float16-methods)
- [es-shims polyfill of `Math.f16round`](https://www.npmjs.com/package/math.f16round)
- [Math.fround()](Web-JavaScript-Reference-Global_Objects-Math-fround--b6e69828e6.md)
- [Math.round()](Web-JavaScript-Reference-Global_Objects-Math-round--4b05bd0ea4.md)
