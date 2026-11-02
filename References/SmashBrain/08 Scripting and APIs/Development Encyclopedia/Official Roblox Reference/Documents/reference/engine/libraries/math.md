---
title: math — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-library
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/libraries/math.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/math.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# math

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/math.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A library of math functions.


This library is an interface to the standard C math library, providing all of
its functions inside the [math](math.md) table.


## Properties

### math.e

The value of Euler's number, e.


The value of Euler's number, e.


**Type:** number

### math.huge

Returns a value larger than or equal to any other numerical value (about
2<sup>1024</sup>).


Returns a value larger than or equal to any other numerical value (about
2<sup>1024</sup>). Dividing a positive number by zero yields this same
value.


**Type:** number

### math.nan

A NaN value, as defined by the IEEE 754 standard.


A NaN value, as defined by the IEEE 754 standard. Comparing directly to
`math.nan` will always return false; use [math.isnan()](math.md) instead.


**Type:** number

### math.phi

The value of the golden ratio.


The value of the golden ratio.


**Type:** number

### math.pi

The value of pi.


The value of pi.


**Type:** number

### math.sqrt2

The value of the square root of 2.


The value of the square root of 2.


**Type:** number

### math.tau

The value of tau, which is defined as `2 * math.pi`.


The value of tau, which is defined as `2 * math.pi`.


**Type:** number

## Functions

### math.abs

Returns the absolute value of `x`.


Returns the absolute value of `x`.


**Parameters**

- x (`number`): The number to return the absolute value of.


**Returns**

- result (`number`): The absolute value of `x`.


### math.acos

Returns the arc cosine of `x`.


Returns the arc cosine of `x`.


**Parameters**

- x (`number`): The cosine value, between `-1` and `1`.


**Returns**

- result (`number`): The angle in radians whose cosine is `x`, in the range `[0, pi]`.


### math.asin

Returns the arc sine of `x`.


Returns the arc sine of `x`.


**Parameters**

- x (`number`): The sine value, between `-1` and `1`.


**Returns**

- result (`number`): The angle in radians whose sine is `x`, in the range `[-pi/2, pi/2]`.


### math.atan

Returns the arc tangent of `x` in radians.


Returns the arc tangent of `x` in radians.


**Parameters**

- x (`number`): The value to compute the arc tangent of.


**Returns**

- result (`number`): The arc tangent of `x` in radians, in the range `[-pi/2, pi/2]`.


### math.atan2

Returns the arc tangent of `y`/`x` (in radians) while using the signs of
both parameters to find the quadrant of the result.


Returns the arc tangent of `y`/`x` (in radians) while using the signs of
both parameters to find the quadrant of the result. It also handles
correctly the case of `x` being zero.


**Parameters**

- y (`number`): The **Y** coordinate.


- x (`number`): The **X** coordinate.


**Returns**

- result (`number`): The arc tangent of `y`/`x` in radians, in the range `[-pi, pi]`.


### math.ceil

Returns the smallest integer larger than or equal to `x`.


Returns the smallest integer larger than or equal to `x`.


**Parameters**

- x (`number`): The number to round up.


**Returns**

- result (`int`): The smallest integer greater than or equal to `x`.


### math.clamp

Returns a number between `min` and `max`, inclusive.


Returns a number between `min` and `max`, inclusive.


**Parameters**

- x (`number`): The number to clamp.


- min (`number`): The minimum value of the range.


- max (`number`): The maximum value of the range; must be greater than or equal to
`min`.


**Returns**

- result (`number`): `x` constrained to the range `[`min`, `max`]`.


### math.cos

Returns the cosine of `x`, assumed to be in radians.


Returns the cosine of `x`, assumed to be in radians.


**Parameters**

- x (`number`): The angle in radians.


**Returns**

- result (`number`): The cosine of `x`.


### math.cosh

Returns the hyperbolic cosine of `x`.


Returns the hyperbolic cosine of `x`.


**Parameters**

- x (`number`): The number to compute the hyperbolic cosine of.


**Returns**

- result (`number`): The hyperbolic cosine of `x`.


### math.deg

Returns the angle `x` (given in radians) in degrees.


Returns the angle `x` (given in radians) in degrees.


**Parameters**

- x (`number`): The angle in radians to convert.


**Returns**

- result (`number`): The angle `x` converted to degrees.


### math.exp

Returns the value `e`^`x`.


Returns the value `e`^`x`.


**Parameters**

- x (`number`): The exponent.


**Returns**

- result (`number`): The value of `e` raised to the power `x`.


### math.floor

Returns the largest integer smaller than or equal to `x`.


Returns the largest integer smaller than or equal to `x`.


**Parameters**

- x (`number`): The number to round down.


**Returns**

- result (`int`): The largest integer less than or equal to `x`.


### math.fmod

Returns the remainder of the division of `x` by `y` that rounds the
quotient towards zero.


Returns the remainder of the division of `x` by `y` that rounds the
quotient towards zero.


**Parameters**

- x (`number`): The dividend.


- y (`number`): The divisor.


**Returns**

- result (`number`): The remainder of the division of `x` by `y`.


### math.frexp

Returns `m` and `e` such that `x` = `m`\*`2`^`e`.


Returns `m` and `e` such that `x` = `m`\*`2`^`e`. `e` is an integer and
the absolute value of `m` is in the range of `0.5` to `1` (inclusive of
`0.5` but exclusive of `1`), or zero when `x` is zero.


**Parameters**

- x (`number`): The number to decompose into mantissa and exponent.


**Returns**

- result (`number`): The mantissa `m`, a value whose absolute value is in `[0.5, 1)` or
zero.


- result (`int`): The exponent `e` such that `x = m * 2^e`.


### math.isfinite

Returns true if `x` is a finite number.


Returns true if `x` is a finite number, meaning it is neither NaN nor
positive or negative infinity (±[math.huge](https://create.roblox.com/docs/reference/engine/libraries/math.md%29).


**Parameters**

- x (`number`): The number to test.


**Returns**

- result (`boolean`): True if `x` is neither NaN nor infinity, false otherwise.


### math.isinf

Returns true if `x` is positive or negative infinity and false otherwise.


Returns true if `x` is positive or negative infinity
(±[math.huge](https://create.roblox.com/docs/reference/engine/libraries/math.md%29) and false otherwise.


**Parameters**

- x (`number`): The number to test.


**Returns**

- result (`boolean`): True if `x` is positive or negative infinity, false otherwise.


### math.isnan

Returns true if `x` is not a number (NaN) and false otherwise.


Returns true if `x` is not a number (NaN) and false otherwise.


**Parameters**

- x (`number`): The number to test.


**Returns**

- result (`boolean`): True if `x` is NaN, false otherwise.


### math.ldexp

Returns `x`\*`2`^`e` (`e` should be an integer).


Returns `x`\*`2`^`e` (`e` should be an integer).


**Parameters**

- x (`number`): The mantissa value.


- e (`int`): The integer exponent.


**Returns**

- result (`number`): The value `x * 2^e`.


### math.lerp

Returns the linear interpolation between `a` and `b`.


Returns the linear interpolation between `a` and `b` based on the factor
`t`.

This function uses the formula `a`+`(b-a)`\*`t`. `t` is typically between
`0` and `1` but values outside this range are acceptable.


**Parameters**

- a (`number`): The starting value.


- b (`number`): The ending value.


- t (`number`): The interpolation factor, typically between `0` and `1`.


**Returns**

- result (`number`): The interpolated value between `a` and `b`.


### math.log

Returns the logarithm of `x` using the given base.


Returns the logarithm of `x` using the given base, or the mathematical
constant `e` if no base is provided (natural logarithm).


**Parameters**

- x (`number`): The number to compute the logarithm of.


- base (`number`): The base of the logarithm, the constant `e` by default.


**Returns**

- result (`number`): The logarithm of `x` in the given base.


### math.log10

Returns the base-10 logarithm of `x`.


Returns the base-10 logarithm of `x`.


**Parameters**

- x (`number`): The number to compute the base-10 logarithm of.


**Returns**

- result (`number`): The base-10 logarithm of `x`.


### math.map

Returns the value of `x` mapped from one range to another.


Returns a value that represents `x` mapped linearly from the input range
(`inmin` to `inmax`) to the output range (`outmin` to `outmax`). This is
achieved by determining the relative position of `x` within the input
range and applying that ratio to the output range.


**Parameters**

- x (`number`): The number to be mapped.


- inmin (`number`): The lower bound of the input range.


- inmax (`number`): The upper bound of the input range.


- outmin (`number`): The lower bound of the output range.


- outmax (`number`): The upper bound of the output range.


**Returns**

- result (`number`): The value of `x` mapped to the output range.


### math.max

Returns the maximum value among the numbers passed to the function.


Returns the maximum value among the numbers passed to the function.


**Parameters**

- x (`number`): The first number to compare.


- ... (`number`): Additional numbers to compare.


**Returns**

- result (`number`): The largest value among all arguments.


### math.min

Returns the minimum value among the numbers passed to the function.


Returns the minimum value among the numbers passed to the function.


**Parameters**

- x (`number`): The first number to compare.


- ... (`number`): Additional numbers to compare.


**Returns**

- result (`number`): The smallest value among all arguments.


### math.modf

Returns two numbers: the integral part of `x` and the fractional part of
`x`.


Returns two numbers: the integral part of `x` and the fractional part of
`x`.


**Parameters**

- x (`number`): The number to split into integral and fractional parts.


**Returns**

- result (`number`): The integral part of `x`.


- result (`number`): The fractional part of `x`.


### math.noise

Returns a Perlin noise value.


Returns a Perlin noise value. The returned value is most often between the
range of `-1` to `1` (inclusive) but sometimes may be outside that range;
if the interval is critical to you, use [math.clamp(noise, -1, 1)](math.md)
on the output.

If you leave arguments out, they will be interpreted as zero, so
[math.noise(1.158)](math.md) is equivalent to
[math.noise(1.158, 0, 0)](math.md) and [math.noise(1.158, 5.723)](math.md)
is equivalent to [math.noise(1.158, 5.723, 0)](math.md).

Note that this function uses a Perlin noise algorithm to assign fixed
values to coordinates. For example, [math.noise(1.158, 5.723)](math.md)
will always return `0.48397532105446` and [math.noise(1.158, 6)](math.md)
will always return `0.15315161645412`.

If `x`, `y`, and `z` are all integers, the return value will be `0`. For
fractional values of `x`, `y`, and `z`, the return value will gradually
fluctuate between `-0.5` and `0.5`. For coordinates that are close to each
other, the return values will also be close to each other.

The noise repeats with a period of `256` on each axis, so
[math.noise(x, y, z)](math.md) and [math.noise(x + 256, y, z)](math.md)
return identical values.


**Parameters**

- x (`number`): The **X** coordinate of the sample point.


- y (`number`): The **Y** coordinate of the sample point.


- z (`number`): The **Z** coordinate of the sample point.


**Returns**

- result (`number`): A Perlin noise value, typically between `-1` and `1`.


### math.pow

Returns `x`^`y`.


Returns `x`^`y` (you can also use the expression `x`^`y` to compute this
value).


**Parameters**

- x (`number`): The base value.


- y (`number`): The exponent value.


**Returns**

- result (`number`): The value `x` raised to the power `y`.


### math.rad

Returns the angle `x` (given in degrees) in radians.


Returns the angle `x` (given in degrees) in radians.


**Parameters**

- x (`number`): The angle in degrees to convert.


**Returns**

- result (`number`): The angle `x` converted to radians.


### math.random

Returns a random number within the range provided.


When called without arguments, returns a uniform pseudo-random real number
in the range of `0` to `1` (inclusive of `0` but exclusive of `1`).

When called with an integer number `m`, returns a uniform pseudo-random
integer in the range of `1` to `m`, inclusive.

When called with two integer numbers `m` and `n`, returns a uniform
pseudo-random integer in the range of `m` to `n`, inclusive.

Internally, this uses a 32-bit PCG (Permuted Congruential Generator) which
achieves excellent statistical performance and makes its output hard to
predict.


**Parameters**

- m (`number`): When used alone, the upper bound of the integer range (lower bound is
`1`). When used with `n`, the lower bound.


- n (`number`): The upper bound of the integer range.


**Returns**

- result (`number`): A pseudo-random number within the specified range.


### math.randomseed

Sets `x` as the seed for the pseudo-random generator.


Sets `x` as the seed for the pseudo-random generator: equal seeds produce
equal sequences of numbers.


**Parameters**

- x (`number`): The seed value for the pseudo-random number generator.


**Returns**

- result (`()`): 

### math.round

Returns the integer with the smallest difference between it and the given
number.


Returns the integer with the smallest difference between it and the given
number. For example, the value `5.8` returns `6`.

For values like `0.5` that are equidistant to two integers, the value with
the greater difference between it and zero is chosen. In other words, the
function "rounds away from zero" such that `0.5` rounds to `1` and `-0.5`
rounds to `-1`.


**Parameters**

- x (`number`): The value to be rounded.


**Returns**

- result (`number`): The nearest integer to `x`, rounding away from zero for midpoints.


### math.sign

Returns `-1` if `x` is less than `0`, `0` if `x` equals `0`, or `1` if `x`
is greater than `0`.


Returns `-1` if `x` is less than `0`, `0` if `x` equals `0`, or `1` if `x`
is greater than `0`.


**Parameters**

- x (`number`): The number to determine the sign of.


**Returns**

- result (`int`): `-1` if `x` is negative, `0` if `x` is zero, or `1` if `x` is
positive.


### math.sin

Returns the sine of `x`, assumed to be in radians.


Returns the sine of `x`, assumed to be in radians.


**Parameters**

- x (`number`): The angle in radians.


**Returns**

- result (`number`): The sine of `x`.


### math.sinh

Returns the hyperbolic sine of `x`.


Returns the hyperbolic sine of `x`.


**Parameters**

- x (`number`): The number to compute the hyperbolic sine of.


**Returns**

- result (`number`): The hyperbolic sine of `x`.


### math.sqrt

Returns the square root of `x`.


Returns the square root of `x`. You can also use the expression `x`^`0.5`
to compute this value.


**Parameters**

- x (`number`): The number to compute the square root of.


**Returns**

- result (`number`): The square root of `x`.


### math.tan

Returns the tangent of `x`, assumed to be in radians.


Returns the tangent of `x`, assumed to be in radians.


**Parameters**

- x (`number`): The angle in radians.


**Returns**

- result (`number`): The tangent of `x`.


### math.tanh

Returns the hyperbolic tangent of `x`.


Returns the hyperbolic tangent of `x`.


**Parameters**

- x (`number`): The number to compute the hyperbolic tangent of.


**Returns**

- result (`number`): The hyperbolic tangent of `x`.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20libraries.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Libraries.md#math) — 15 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
