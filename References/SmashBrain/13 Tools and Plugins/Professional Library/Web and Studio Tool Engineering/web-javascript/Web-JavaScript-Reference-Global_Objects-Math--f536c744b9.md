---
title: MDN — Math
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ef954e737b224ad216cbde0a76573f51ab019c017a104c8be3071db92c613163
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 748
---

# MDN — Math

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Math.acos()](Web-JavaScript-Reference-Global_Objects-Math-acos--9ad19ad1fc.md) · [Math.acosh()](Web-JavaScript-Reference-Global_Objects-Math-acosh--ab840439eb.md) · [Math.asin()](Web-JavaScript-Reference-Global_Objects-Math-asin--95d0771160.md) · [Math.asinh()](Web-JavaScript-Reference-Global_Objects-Math-asinh--afbc3ef90e.md) · [Math.atan()](Web-JavaScript-Reference-Global_Objects-Math-atan--853f79dd8f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/math/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/math/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-namespace`
- browser-compat: `javascript.builtins.Math`

## Reference text

The **`Math`** namespace object contains static properties and methods for mathematical constants and functions.

`Math` works with the [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) type. It doesn't work with [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md).

## Description

Unlike most global objects, `Math` is not a constructor. You cannot use it with the [`new` operator](Web-JavaScript-Reference-Operators-new--d988be5629.md) or invoke the `Math` object as a function. All properties and methods of `Math` are static.

> [!NOTE]
> Many `Math` functions have a precision that's _implementation-dependent_.
>
> This means that different browsers can give a different result. Even the same JavaScript engine on a different OS or architecture can give different results!

## Static properties

- [Math.E](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/E)
  - : Euler's number and the base of natural logarithms; approximately `2.718`.
- [Math.LN10](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/LN10)
  - : Natural logarithm of `10`; approximately `2.303`.
- [Math.LN2](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/LN2)
  - : Natural logarithm of `2`; approximately `0.693`.
- [Math.LOG10E](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/LOG10E)
  - : Base-10 logarithm of `E`; approximately `0.434`.
- [Math.LOG2E](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/LOG2E)
  - : Base-2 logarithm of `E`; approximately `1.443`.
- [Math.PI](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/PI)
  - : Ratio of a circle's circumference to its diameter; approximately `3.14159`.
- [Math.SQRT1_2](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/SQRT1_2)
  - : Square root of ½; approximately `0.707`.
- [Math.SQRT2](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/SQRT2)
  - : Square root of `2`; approximately `1.414`.
- `Math[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Math"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Static methods

- [Math.abs()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/abs)
  - : Returns the absolute value of the input.
- [Math.acos()](Web-JavaScript-Reference-Global_Objects-Math-acos--9ad19ad1fc.md)
  - : Returns the arccosine of the input.
- [Math.acosh()](Web-JavaScript-Reference-Global_Objects-Math-acosh--ab840439eb.md)
  - : Returns the hyperbolic arccosine of the input.
- [Math.asin()](Web-JavaScript-Reference-Global_Objects-Math-asin--95d0771160.md)
  - : Returns the arcsine of the input.
- [Math.asinh()](Web-JavaScript-Reference-Global_Objects-Math-asinh--afbc3ef90e.md)
  - : Returns the hyperbolic arcsine of a number.
- [Math.atan()](Web-JavaScript-Reference-Global_Objects-Math-atan--853f79dd8f.md)
  - : Returns the arctangent of the input.
- [Math.atan2()](Web-JavaScript-Reference-Global_Objects-Math-atan2--06e2f1afba.md)
  - : Returns the arctangent of the quotient of its arguments.
- [Math.atanh()](Web-JavaScript-Reference-Global_Objects-Math-atanh--7faa5a08c8.md)
  - : Returns the hyperbolic arctangent of the input.
- [Math.cbrt()](Web-JavaScript-Reference-Global_Objects-Math-cbrt--f7155d4417.md)
  - : Returns the cube root of the input.
- [Math.ceil()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/ceil)
  - : Returns the smallest integer greater than or equal to the input.
- [Math.clz32()](Web-JavaScript-Reference-Global_Objects-Math-clz32--26f604e01e.md)
  - : Returns the number of leading zero bits of the 32-bit integer input.
- [Math.cos()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/cos)
  - : Returns the cosine of the input.
- [Math.cosh()](Web-JavaScript-Reference-Global_Objects-Math-cosh--ee99f59be5.md)
  - : Returns the hyperbolic cosine of the input.
- [Math.exp()](Web-JavaScript-Reference-Global_Objects-Math-exp--5236c2c677.md)
  - : Returns e<sup>x</sup>, where x is the argument, and e is Euler's number (`2.718`…, the base of the natural logarithm).
- [Math.expm1()](Web-JavaScript-Reference-Global_Objects-Math-expm1--33744fd8a1.md)
  - : Returns subtracting `1` from `exp(x)`.
- [Math.floor()](Web-JavaScript-Reference-Global_Objects-Math-floor--5db194fd60.md)
  - : Returns the largest integer less than or equal to the input.
- [Math.f16round()](Web-JavaScript-Reference-Global_Objects-Math-f16round--02dd6216c5.md)
  - : Returns the nearest [half precision](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) float representation of the input.
- [Math.fround()](Web-JavaScript-Reference-Global_Objects-Math-fround--b6e69828e6.md)
  - : Returns the nearest [single precision](https://en.wikipedia.org/wiki/Single-precision_floating-point_format) float representation of the input.
- [Math.hypot()](Web-JavaScript-Reference-Global_Objects-Math-hypot--0c94d6db65.md)
  - : Returns the square root of the sum of squares of its arguments.
- [Math.imul()](Web-JavaScript-Reference-Global_Objects-Math-imul--0a451960c4.md)
  - : Returns the result of the 32-bit integer multiplication of the inputs.
- [Math.log()](Web-JavaScript-Reference-Global_Objects-Math-log--dfb9bc090f.md)
  - : Returns the natural logarithm (㏒<sub>e</sub>; also, ㏑) of the input.
- [Math.log10()](Web-JavaScript-Reference-Global_Objects-Math-log10--85b564dd43.md)
  - : Returns the base-10 logarithm of the input.
- [Math.log1p()](Web-JavaScript-Reference-Global_Objects-Math-log1p--9426c9c70d.md)
  - : Returns the natural logarithm (㏒<sub>e</sub>; also ㏑) of `1 + x` for the number `x`.
- [Math.log2()](Web-JavaScript-Reference-Global_Objects-Math-log2--f81c345c5c.md)
  - : Returns the base-2 logarithm of the input.
- [Math.max()](Web-JavaScript-Reference-Global_Objects-Math-max--6b89bdeed3.md)
  - : Returns the largest of zero or more numbers.
- [Math.min()](Web-JavaScript-Reference-Global_Objects-Math-min--196a9f37a7.md)
  - : Returns the smallest of zero or more numbers.
- [Math.pow()](Web-JavaScript-Reference-Global_Objects-Math-pow--f10d9614e5.md)
  - : Returns base `x` to the exponent power `y` (that is, `x`<sup><code>y</code></sup>).
- [Math.random()](Web-JavaScript-Reference-Global_Objects-Math-random--0b3066f363.md)
  - : Returns a pseudo-random number between `0` and `1`.
- [Math.round()](Web-JavaScript-Reference-Global_Objects-Math-round--4b05bd0ea4.md)
  - : Returns the value of the input rounded to the nearest integer.
- [Math.sign()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sign)
  - : Returns the sign of the input, indicating whether it is positive, negative, or zero.
- [Math.sin()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sin)
  - : Returns the sine of the input.
- [Math.sinh()](Web-JavaScript-Reference-Global_Objects-Math-sinh--875f6294fa.md)
  - : Returns the hyperbolic sine of the input.
- [Math.sqrt()](Web-JavaScript-Reference-Global_Objects-Math-sqrt--5da4120205.md)
  - : Returns the positive square root of the input.
- [Math.sumPrecise()](Web-JavaScript-Reference-Global_Objects-Math-sumPrecise--5f67721d2b.md)
  - : Returns the sum of a passed iterable of numbers, avoiding floating point precision loss in intermediate results.
- [Math.tan()](Web-JavaScript-Reference-Global_Objects-Math-tan--bf5fee2425.md)
  - : Returns the tangent of the input.
- [Math.tanh()](Web-JavaScript-Reference-Global_Objects-Math-tanh--e78c098ef1.md)
  - : Returns the hyperbolic tangent of the input.
- [Math.trunc()](Web-JavaScript-Reference-Global_Objects-Math-trunc--319b47da26.md)
  - : Returns the integer portion of the input, removing any fractional digits.

## Examples

### Converting between degrees and radians

The trigonometric functions `sin()`, `cos()`, `tan()`, `asin()`, `acos()`, `atan()`, and `atan2()` expect (and return) angles in _radians_.

Since humans tend to think in degrees, and some functions (such as CSS transforms) can accept degrees, it is a good idea to keep functions handy that convert between the two:

```js
function degToRad(degrees) {
  return degrees * (Math.PI / 180);
}

function radToDeg(rad) {
  return rad / (Math.PI / 180);
}
```

### Calculating the height of an equilateral triangle

If we want to calculate the height of an equilateral triangle, and we know its side length is 100, we can use the formulae _length of the adjacent multiplied by the tangent of the angle is equal to the opposite._

[Source image: An equilateral triangle where a perpendicular of one edge is drawn from the opposite vertex, forming a right triangle with three sides marked as "adjacent", "opposite", and "hypotenuse". The angle between the "adjacent" and "hypotenuse" sides is 60 degrees.](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/trigonometry.png)

In JavaScript, we can do this with the following:

```js
50 * Math.tan(degToRad(60));
```

We use our `degToRad()` function to convert 60 degrees to radians, as [Math.tan()](Web-JavaScript-Reference-Global_Objects-Math-tan--bf5fee2425.md) expects an input value in radians.

### Returning a random integer between two bounds

This can be achieved with a combination of [Math.random()](Web-JavaScript-Reference-Global_Objects-Math-random--0b3066f363.md) and [Math.floor()](Web-JavaScript-Reference-Global_Objects-Math-floor--5db194fd60.md):

```js
function random(min, max) {
  const num = Math.floor(Math.random() * (max - min + 1)) + min;
  return num;
}

random(1, 10);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math)

## See also

- [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)
