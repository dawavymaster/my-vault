---
title: MDN — WebAssembly SIMD conversion instructions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 68f8a5e7fa803501b22ec310ceb89458dc477ccc39de7d749674a9f6767946fd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 885
---

# MDN — WebAssembly SIMD conversion instructions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [trunc: Wasm numeric instruction](WebAssembly-Reference-Numeric-trunc--c870e39338.md) · [replace_lane: Wasm SIMD conversion instruction](WebAssembly-Reference-SIMD-conversion-replace_lane--3fcd96e078.md) · [shuffle: Wasm SIMD conversion instruction](WebAssembly-Reference-SIMD-conversion-shuffle--c6cb2c59ec.md) · [splat: Wasm SIMD conversion instruction](WebAssembly-Reference-SIMD-conversion-splat--2b0b02baff.md) · [swizzle: Wasm SIMD conversion instruction](WebAssembly-Reference-SIMD-conversion-swizzle--64a6128857.md) · [trunc_sat_f32x4_s: Wasm SIMD conversion instruction](WebAssembly-Reference-SIMD-conversion-trunc_sat_f32x4_s--2078946b5a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/conversion/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/conversion/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

WebAssembly SIMD conversion instructions.

## Convert between types

- [`convert_low_i32x4_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/convert_low_i32x4_s)
  - : Converts the lanes of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) `f64x2` value interpretation into a signed `i32x4` value interpretation.
- [`convert_low_i32x4_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/convert_low_i32x4_u)
  - : Converts the lanes of a `v128` `f64x2` value interpretation into an unsigned `i32x4` value interpretation.
- [`convert_i32x4_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/convert_i32x4_s)
  - : Converts the lanes of a `v128` `f32x4` value interpretation into a signed `i32x4` value interpretation.
- [`convert_i32x4_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/convert_i32x4_u)
  - : Converts the lanes of a `v128` `f32x4` value interpretation into an unsigned `i32x4` value interpretation.
- [`demote_f64x2_zero`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/demote_f64x2_zero)
  - : Converts the lanes of a `v128` `f64x2` value interpretation into an `f32x4` value interpretation. The two higher lanes of the result are initialized to zero.
- [`promote_low_f32x4`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/promote_low_f32x4)
  - : Converts the first two lanes of a `v128` `f32x4` value interpretation into an `f64x2` value interpretation.

## Convert from narrower to wider type

- [`extend_high_i8x16_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_high_i8x16_s)
  - : Converts lanes 8–15 of a signed `v128` `i8x16` value interpretation into an `i16x8` value interpretation.
- [`extend_high_i8x16_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_high_i8x16_u)
  - : Converts lanes 8–15 of an unsigned `v128` `i8x16` value interpretation into an `i16x8` value interpretation.
- [`extend_high_i16x8_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_high_i16x8_s)
  - : Converts lanes 4–7 of a signed `v128` `i16x8` value interpretation into an `i32x4` value interpretation.
- [`extend_high_i16x8_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_high_i16x8_u)
  - : Converts lanes 4–7 of an unsigned `v128` `i16x8` value interpretation into an `i32x4` value interpretation.
- [`extend_high_i32x4_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_high_i32x4_s)
  - : Converts lanes 2–3 of a signed `v128` `i32x4` value interpretation into an `i64x2` value interpretation.
- [`extend_high_i32x4_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_high_i32x4_u)
  - : Converts lanes 2–3 of an unsigned `v128` `i32x4` value interpretation into an `i64x2` value interpretation.
- [`extend_low_i8x16_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_low_i8x16_s)
  - : Converts lanes 0–7 of a signed `v128` `i8x16` value interpretation into an `i16x8` value interpretation.
- [`extend_low_i8x16_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_low_i8x16_u)
  - : Converts lanes 0–7 of an unsigned `v128` `i8x16` value interpretation into an `i16x8` value interpretation.
- [`extend_low_i16x8_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_low_i16x8_s)
  - : Converts lanes 0–3 of a signed `v128` `i16x8` value interpretation into an `i32x4` value interpretation.
- [`extend_low_i16x8_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_low_i16x8_u)
  - : Converts lanes 0–3 of an unsigned `v128` `i16x8` value interpretation into an `i32x4` value interpretation.
- [`extend_low_i32x4_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_low_i32x4_s)
  - : Converts lanes 0–1 of a signed `v128` `i32x4` value interpretation into an `i64x2` value interpretation.
- [`extend_low_i32x4_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_low_i32x4_u)
  - : Converts lanes 0–1 of an unsigned `v128` `i32x4` value interpretation into an `i64x2` value interpretation.

## Convert from wider to narrower type

- [`narrow_i16x8_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/narrow_i16x8_s)
  - : Converts two signed `v128` `i16x8` value interpretations into an `i8x16` value interpretation.
- [`narrow_i16x8_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/narrow_i16x8_u)
  - : Converts two signed `v128` `i16x8` value interpretations into an `i8x16` value interpretation using unsigned saturation.
- [`narrow_i32x4_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/narrow_i32x4_s)
  - : Converts two signed `v128` `i32x4` value interpretations into an `i16x8` value interpretation.
- [`narrow_i32x4_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/narrow_i32x4_u)
  - : Converts two signed `v128` `i32x4` value interpretations into an `i16x8` value interpretation using unsigned saturation.

## Value replacement

- [`replace_lane`](WebAssembly-Reference-SIMD-conversion-replace_lane--3fcd96e078.md)
  - : Replaces the specified lane of a `v128` value interpretation with a new value and returns the resulting `v128` value interpretation.
- [`shuffle`](WebAssembly-Reference-SIMD-conversion-shuffle--c6cb2c59ec.md)
  - : Returns a new `v128` value interpretation with its lane values selected from two input `v128` values, determined by provided index values.
- [`splat`](WebAssembly-Reference-SIMD-conversion-splat--2b0b02baff.md)
  - : Copies the same value to all lanes of a `v128` value interpretation.
- [`swizzle`](WebAssembly-Reference-SIMD-conversion-swizzle--64a6128857.md)
  - : Returns a new `v128` value interpretation with its lane values selected from an input `v128` value, determined by indices provided in a second input `v128`.

## SIMD-specific trunc instructions

- [`trunc_sat_f32x4_s`](WebAssembly-Reference-SIMD-conversion-trunc_sat_f32x4_s--2078946b5a.md)
  - : Performs a [saturating](https://en.wikipedia.org/wiki/Saturation_arithmetic) conversion of the lanes of a `v128` `f32x4` value interpretation into a signed `i32x4` value interpretation, clamping the output to the range allowed by the value type.
- [`trunc_sat_f32x4_u`](WebAssembly-Reference-SIMD-conversion-trunc_sat_f32x4_u--6db0705230.md)
  - : Performs a saturating conversion of the lanes of a `v128` `f32x4` value interpretation into an unsigned `i32x4` value interpretation, clamping the output to the range allowed by the value type.
- [`trunc_sat_f64x2_s_zero`](WebAssembly-Reference-SIMD-conversion-trunc_sat_f64x2_s_zero--5d778a398a.md)
  - : Performs a saturating conversion of the lanes of a `v128` `f64x2` value interpretation into a signed `i32x4` value interpretation, clamping the output to the range allowed by the value type. The two higher lanes of the result are initialized to zero.
- [`trunc_sat_f64x2_u_zero`](WebAssembly-Reference-SIMD-conversion-trunc_sat_f64x2_u_zero--d0e89b92b1.md)
  - : Performs a saturating conversion of the lanes of a `v128` `f64x2` value interpretation into an unsigned `i32x4` value interpretation, clamping the output to the range allowed by the value type. The two higher lanes of the result are initialized to zero.

> [!NOTE]
> See also the non-SIMD-specific [`trunc`](WebAssembly-Reference-Numeric-trunc--c870e39338.md) instruction.
