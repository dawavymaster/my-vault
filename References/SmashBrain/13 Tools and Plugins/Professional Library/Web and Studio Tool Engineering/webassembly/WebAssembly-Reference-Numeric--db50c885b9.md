---
title: MDN — WebAssembly numeric instructions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 80802425584a813e50db24f0ebee18c73aad91744e9ac9ab8cb322407caa04af
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1119
---

# MDN — WebAssembly numeric instructions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [abs: Wasm numeric instruction](WebAssembly-Reference-Numeric-abs--52a460cd99.md) · [add: Wasm numeric instruction](WebAssembly-Reference-Numeric-add--573812512a.md) · [add128: Wasm numeric instruction](WebAssembly-Reference-Numeric-add128--6fb1cd227b.md) · [and: Wasm numeric instruction](WebAssembly-Reference-Numeric-and--654eb87eb1.md) · [ceil: Wasm numeric instruction](WebAssembly-Reference-Numeric-ceil--1a0c017739.md) · [const: Wasm numeric instruction](WebAssembly-Reference-Numeric-const--045aa1224a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

WebAssembly numeric instructions.

## Constants

- [`const`](WebAssembly-Reference-Numeric-const--045aa1224a.md)
  - : Declare a constant number.

## Comparison

- [`eq`](WebAssembly-Reference-Numeric-eq--676f8e8918.md)
  - : Check if two numbers are equal.
- [`eqz`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/eqz)
  - : Check if a number is equal to `0`.
- [`ne`](WebAssembly-Reference-Numeric-ne--36fb474a19.md)
  - : Check if two numbers are not equal.
- [`gt`](WebAssembly-Reference-Numeric-gt--c4c01166db.md)
  - : Check if a floating point number is greater than another floating point number.
- [`gt_s`](WebAssembly-Reference-Numeric-gt_s--a3fd726554.md)
  - : Check if a signed integer is greater than another signed integer.
- [`gt_u`](WebAssembly-Reference-Numeric-gt_u--1f38a49e87.md)
  - : Check if an unsigned integer is greater than another unsigned integer.
- [`lt`](WebAssembly-Reference-Numeric-lt--bb44479ab0.md)
  - : Check if a floating point number is less than another floating point number.
- [`lt_s`](WebAssembly-Reference-Numeric-lt_s--13de497e87.md)
  - : Check if a signed integer is less than another signed integer.
- [`lt_u`](WebAssembly-Reference-Numeric-lt_u--002f342384.md)
  - : Check if an unsigned integer is less than another unsigned integer.
- [`ge`](WebAssembly-Reference-Numeric-ge--e1aef482e1.md)
  - : Check if a floating point number is greater than or equal to another floating point number.
- [`ge_s`](WebAssembly-Reference-Numeric-ge_s--51cb5f4617.md)
  - : Check if a signed integer is greater than or equal to another signed integer.
- [`ge_u`](WebAssembly-Reference-Numeric-ge_u--6b2a65e7d7.md)
  - : Check if an unsigned integer is greater than or equal to another unsigned integer.
- [`le`](WebAssembly-Reference-Numeric-le--e948602d1f.md)
  - : Check if a floating point number is less than or equal to another floating point number.
- [`le_s`](WebAssembly-Reference-Numeric-le_s--cc07048c7c.md)
  - : Check if a signed integer is less than or equal to another signed integer.
- [`le_u`](WebAssembly-Reference-Numeric-le_u--1be588b606.md)
  - : Check if an unsigned integer is less than or equal to another unsigned integer.

## Arithmetic

- [`add`](WebAssembly-Reference-Numeric-add--573812512a.md)
  - : Add two numbers.
- [`sub`](WebAssembly-Reference-Numeric-sub--9aeb6db5f8.md)
  - : Subtract one number from another number.
- [`mul`](WebAssembly-Reference-Numeric-mul--9211e922c5.md)
  - : Multiply one number by another number.
- [`div`](WebAssembly-Reference-Numeric-div--19d06b9c5b.md)
  - : Divide one number by another number.
- [`rem`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/rem)
  - : Calculate the remainder left over when one integer is divided by another integer.

## Wide arithmetic

- [`add128`](WebAssembly-Reference-Numeric-add128--6fb1cd227b.md)
  - : Add two 128-bit integers, represented by four 64-bit integers, to produce a 128-bit result represented by two 64-bit integers.
- [`mul_wide_s`](WebAssembly-Reference-Numeric-mul_wide_s--c96a94e55c.md)
  - : Multiply two signed 64-bit integers to produce a signed 128-bit result represented by two 64-bit integers.
- [`mul_wide_u`](WebAssembly-Reference-Numeric-mul_wide_u--2142952a69.md)
  - : Multiply two unsigned 64-bit integers to produce an unsigned 128-bit result represented by two 64-bit integers.
- [`sub128`](WebAssembly-Reference-Numeric-sub128--84a243b3a6.md)
  - : Subtract one 128-bit integer, represented by two 64-bit integers, from another to produce a 128-bit result represented by two 64-bit integers.

## Conversion

- [`extend`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/extend)
  - : Convert (extend) `i32` to `i64`.
- [`wrap_i64`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/wrap_i64)
  - : Convert (wrap) `i64` to `i32`.
- [`promote_32`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/promote_32)
  - : Convert (promote) `f32` to `f64`.
- [`demote`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/demote)
  - : Convert (demote) `f64` to `f32`.
- [`convert`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/convert)
  - : Convert integers to floating points.
- [`trunc`](WebAssembly-Reference-Numeric-trunc--c870e39338.md)
  - : Gets the value of a floating point number without its fractional part.
- [`trunc_f32_s`](WebAssembly-Reference-Numeric-trunc_f32_s--7f1ca94a0b.md)
  - : Removes the fractional part of an `f32` value and outputs it as a signed integer.
- [`trunc_f32_u`](WebAssembly-Reference-Numeric-trunc_f32_u--507016ba16.md)
  - : Removes the fractional part of an `f32` value and outputs it as an unsigned integer.
- [`trunc_f64_s`](WebAssembly-Reference-Numeric-trunc_f64_s--d42f6754ed.md)
  - : Removes the fractional part of an `f64` value and outputs it as a signed integer.
- [`trunc_f64_u`](WebAssembly-Reference-Numeric-trunc_f64_u--9602ff218e.md)
  - : Removes the fractional part of an `f64` value and outputs it as an unsigned integer.
- [`reinterpret`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/reinterpret)
  - : Reinterpret the bytes of integers as floating points and vice versa.

## Floating point specific instructions

- [`min`](WebAssembly-Reference-Numeric-min--17fb482867.md)
  - : Get the lower of two numbers.
- [`max`](WebAssembly-Reference-Numeric-max--010f5caa30.md)
  - : Get the higher of two floating point numbers.
- [`nearest`](WebAssembly-Reference-Numeric-nearest--f8f1bfaea7.md)
  - : Round a number to the nearest integer.
- [`ceil`](WebAssembly-Reference-Numeric-ceil--1a0c017739.md)
  - : Round up a number.
- [`floor`](WebAssembly-Reference-Numeric-floor--cf4ca132a0.md)
  - : Round down a number.
- [`trunc`](WebAssembly-Reference-Numeric-trunc--c870e39338.md)
  - : Discard the fractional part of a number.
- [`abs`](WebAssembly-Reference-Numeric-abs--52a460cd99.md)
  - : Get the absolute value of a number.
- [`neg`](WebAssembly-Reference-Numeric-neg--194486645e.md)
  - : Negate a number.
- [`sqrt`](WebAssembly-Reference-Numeric-sqrt--dcce2e76f4.md)
  - : Get the square root of a number.
- [`copysign`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/copysign)
  - : Copy just the sign bit from one number to another.

## Bitwise

- [`and`](WebAssembly-Reference-Numeric-and--654eb87eb1.md)
  - : Used for performing a bitwise AND.
- [`or`](WebAssembly-Reference-Numeric-or--b1c7f0725e.md)
  - : Used for performing a bitwise OR.
- [`xor`](WebAssembly-Reference-Numeric-xor--f3d5b7e313.md)
  - : Used for performing a bitwise XOR.
- [`shl`](WebAssembly-Reference-Numeric-shl--d3f8750904.md)
  - : Used for performing a bitwise left-shift.
- [`shr_s`](WebAssembly-Reference-Numeric-shr_s--4a7489a08f.md)
  - : Used for performing a bitwise right-shift on signed integers.
- [`shr_u`](WebAssembly-Reference-Numeric-shr_u--cb0dc2f7c0.md)
  - : Used for performing a bitwise right-shift on unsigned integers.
- [`rotl`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/rotl)
  - : Used for performing a bitwise left-rotate.
- [`rotr`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/rotr)
  - : Used for performing a bitwise right-rotate.
- [`clz`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/clz)
  - : Count the number of leading zeros in a number's binary representation.
- [`ctz`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ctz)
  - : Count the number of trailing zeros in a number's binary representation.
- [`popcnt`](WebAssembly-Reference-Numeric-popcnt--b83865a210.md)
  - : Count the total amount of 1s in a number's binary representation.

## Sign extension operations

- [`extend8_s`](WebAssembly-Reference-Numeric-extend8_s--62f0ed4935.md)
  - : Sign-extend the low 8 bits of an integer to propagate its sign throughout the entire value.
- [`extend16_s`](WebAssembly-Reference-Numeric-extend16_s--316d1a56b1.md)
  - : Sign-extend the low 16 bits of an integer to propagate its sign throughout the entire value.
- [`extend32_s`](WebAssembly-Reference-Numeric-extend32_s--9ddd575ffe.md)
  - : Sign-extend the low 32 bits of a 64-bit integer to propagate its sign throughout the entire value.
