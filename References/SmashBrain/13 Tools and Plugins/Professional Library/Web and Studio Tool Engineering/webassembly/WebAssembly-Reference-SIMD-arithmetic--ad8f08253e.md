---
title: MDN — WebAssembly SIMD-specific arithmetic instructions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8b2b3a2819e0b3a2e33ac5f488191436e55464d4b6204b396a0e46b9b250f0dd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1193
---

# MDN — WebAssembly SIMD-specific arithmetic instructions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [add_sat_s: Wasm SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic-add_sat_s--d3ef48d682.md) · [add_sat_u: Wasm SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic-add_sat_u--0037451841.md) · [dot_i16x8_s: Wasm SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic-dot_i16x8_s--a24d09040f.md) · [extmul_high_i16x8_s: Wasm SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic-extmul_high_i16x8_s--85ec08fd95.md) · [extmul_high_i16x8_u: Wasm SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic-extmul_high_i16x8_u--a7c02571c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

WebAssembly SIMD-specific arithmetic instructions.

## Add adjacent pairs

- [`extadd_pairwise_i8x16_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extadd_pairwise_i8x16_s)
  - : Adds each adjacent pair of lanes of a signed [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) `i8x16` value interpretation, outputting the results into an `i16x8` value interpretation.
- [`extadd_pairwise_i8x16_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extadd_pairwise_i8x16_u)
  - : Adds each adjacent pair of lanes of an unsigned `v128` `i8x16` value interpretation, outputting the results into an `i16x8` value interpretation.
- [`extadd_pairwise_i16x8_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extadd_pairwise_i16x8_s)
  - : Adds each adjacent pair of lanes of a signed `v128` `i16x8` value interpretation, outputting the results into an `i32x4` value interpretation.
- [`extadd_pairwise_i16x8_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extadd_pairwise_i16x8_u)
  - : Adds each adjacent pair of lanes of an unsigned `v128` `i16x8` value interpretation, outputting the results into an `i32x4` value interpretation.

## Integer dot product

- [`dot_i16x8_s`](WebAssembly-Reference-SIMD-arithmetic-dot_i16x8_s--a24d09040f.md)
  - : Performs a dot product calculation on two signed `v128` `i16x8` value interpretations. The corresponding lanes of the input values are multiplied together, then each adjacent pair of products are added together. The four results of these additions are output as an `i32x4` value interpretation.

## Lane-wise rounding average

- [`avgr_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/avgr_u)
  - : Performs a rounding average of two unsigned `v128` value interpretations. Each lane of the output value is `(a + b + 1) / 2`, rounded up (ceiling division).

## Lane-wise saturating rounding multiplication

- [`q15mulr_sat_s`](WebAssembly-Reference-SIMD-arithmetic-q15mulr_sat_s--cdbb0ca8cd.md)
  - : performs a lane-wise [saturating](https://en.wikipedia.org/wiki/Saturation_arithmetic) rounding multiplication in Q15 format on two signed `v128` `i16x8` value interpretations — clamping the output to the range allowed by the value type (a single `i16x8` value interpretation).

## Min and max

- [`max_s`](WebAssembly-Reference-SIMD-arithmetic-max_s--add23d51bb.md)
  - : Compares two `v128` signed integer value interpretations and returns a new interpretation with each lane set to the greater of that lane index's value on the two inputs.
- [`max_u`](WebAssembly-Reference-SIMD-arithmetic-max_u--b2ddd2e727.md)
  - : Compares two `v128` unsigned integer value interpretations and returns a new interpretation with each lane set to the greater of that lane index's value on the two inputs.
- [`min_s`](WebAssembly-Reference-SIMD-arithmetic-min_s--16a2097038.md)
  - : Compares two `v128` signed integer value interpretations and returns a new interpretation with each lane set to the lower of that lane index's value on the two inputs.
- [`min_u`](WebAssembly-Reference-SIMD-arithmetic-min_u--b7d4689837.md)
  - : Compares two `v128` unsigned integer value interpretations and returns a new interpretation with each lane set to the lower of that lane index's value on the two inputs.
- [`pmax`](WebAssembly-Reference-SIMD-arithmetic-pmax--21ff9c14ff.md)
  - : Compares two `v128` floating point value interpretations and returns a new interpretation with each output lane set to the larger of the corresponding input lanes.
- [`pmin`](WebAssembly-Reference-SIMD-arithmetic-pmin--81b82772e0.md)
  - : Compares two `v128` floating point value interpretations and returns a new interpretation with each output lane set to the smaller of the corresponding input lanes.

## Multiply and extend

- [`extmul_low_i8x16_s`](WebAssembly-Reference-SIMD-arithmetic-extmul_low_i8x16_s--9018901ad9.md)
  - : Takes lanes 0–7 of two signed `v128` `i8x16` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i16x8` value interpretation.
- [`extmul_high_i8x16_s`](WebAssembly-Reference-SIMD-arithmetic-extmul_high_i8x16_s--0438297d10.md)
  - : Takes lanes 8–15 of two signed `v128` `i8x16` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i16x8` value interpretation.
- [`extmul_low_i8x16_u`](WebAssembly-Reference-SIMD-arithmetic-extmul_low_i8x16_u--c4dab6c61e.md)
  - : Takes lanes 0–7 of two unsigned `v128` `i8x16` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i16x8` value interpretation.
- [`extmul_high_i8x16_u`](WebAssembly-Reference-SIMD-arithmetic-extmul_high_i8x16_u--2cedff3c01.md)
  - : Takes lanes 8–15 of two unsigned `v128` `i8x16` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i16x8` value interpretation.
- [`extmul_low_i16x8_s`](WebAssembly-Reference-SIMD-arithmetic-extmul_low_i16x8_s--60c34fa255.md)
  - : Takes lanes 0–3 of two signed `v128` `i16x8` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i32x4` value interpretation.
- [`extmul_high_i16x8_s`](WebAssembly-Reference-SIMD-arithmetic-extmul_high_i16x8_s--85ec08fd95.md)
  - : Takes lanes 4–7 of two signed `v128` `i16x8` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i32x4` value interpretation.
- [`extmul_low_i16x8_u`](WebAssembly-Reference-SIMD-arithmetic-extmul_low_i16x8_u--1c99f92d92.md)
  - : Takes lanes 0–3 of two unsigned `v128` `i16x8` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i32x4` value interpretation.
- [`extmul_high_i16x8_u`](WebAssembly-Reference-SIMD-arithmetic-extmul_high_i16x8_u--a7c02571c7.md)
  - : Takes lanes 4–7 of two unsigned `v128` `i16x8` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i32x4` value interpretation.
- [`extmul_low_i32x4_s`](WebAssembly-Reference-SIMD-arithmetic-extmul_low_i32x4_s--5963798c77.md)
  - : Takes lanes 0–1 of two signed `v128` `i32x4` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i64x2` value interpretation.
- [`extmul_high_i32x4_s`](WebAssembly-Reference-SIMD-arithmetic-extmul_high_i32x4_s--5aa01c6b75.md)
  - : Takes lanes 2–3 of two signed `v128` `i32x4` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i64x2` value interpretation.
- [`extmul_low_i32x4_u`](WebAssembly-Reference-SIMD-arithmetic-extmul_low_i32x4_u--999c98c855.md)
  - : Takes lanes 0–1 of two unsigned `v128` `i32x4` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i64x2` value interpretation.
- [`extmul_high_i32x4_u`](WebAssembly-Reference-SIMD-arithmetic-extmul_high_i32x4_u--bf35c1769e.md)
  - : Takes lanes 2–3 of two unsigned `v128` `i32x4` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i64x2` value interpretation.

## Saturated addition and subtraction

- [`add_sat_s`](WebAssembly-Reference-SIMD-arithmetic-add_sat_s--d3ef48d682.md)
  - : Performs a [saturating](https://en.wikipedia.org/wiki/Saturation_arithmetic) addition of two signed `v128` value interpretations — clamping the output to the range allowed by the value type. Each lane of the output value is the result of adding the corresponding lanes of the input value.
- [`add_sat_u`](WebAssembly-Reference-SIMD-arithmetic-add_sat_u--0037451841.md)
  - : Performs a saturating addition of two unsigned `v128` value interpretations — clamping the output to the range allowed by the value type. Each lane of the output value is the result of adding the corresponding lanes of the input value.
- [`sub_sat_s`](WebAssembly-Reference-SIMD-arithmetic-sub_sat_s--fd54fd4305.md)
  - : Performs a saturating subtraction of two signed `v128` value interpretations — clamping the output to the range allowed by the value type. Each lane of the output value is the result of subtracting the corresponding lane of the second input from the corresponding lane of the first input.
- [`sub_sat_u`](WebAssembly-Reference-SIMD-arithmetic-sub_sat_u--4cd9e09653.md)
  - : performs a saturating subtraction of two unsigned `v128` value interpretations — clamping the output to the range allowed by the value type. Each lane of the output value is the result of subtracting the corresponding lane of the second input from the corresponding lane of the first input.

## See also

- [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md)
