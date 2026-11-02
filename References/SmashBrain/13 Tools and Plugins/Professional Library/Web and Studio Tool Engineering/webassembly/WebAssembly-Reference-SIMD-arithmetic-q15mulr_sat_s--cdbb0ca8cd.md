---
title: 'MDN — q15mulr_sat_s: Wasm SIMD arithmetic instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/q15mulr_sat_s
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6a19d6c0633e8a1e202b1fcc378e1d135d224d604be3290b419d966a8ac9279c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 361
---

# MDN — q15mulr_sat_s: Wasm SIMD arithmetic instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly SIMD-specific arithmetic instructions](WebAssembly-Reference-SIMD-arithmetic--ad8f08253e.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/q15mulr_sat_s) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/q15mulr_sat_s/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/q15mulr_sat_s/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.q15mulr_sat_s`

## Reference text

The **`q15mulr_sat_s`** [SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic--ad8f08253e.md) performs a lane-wise [saturating](https://en.wikipedia.org/wiki/Saturation_arithmetic) rounding multiplication in Q15 format on two signed [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) `i16x8` value interpretations — clamping the output to the range allowed by the value type (a single `i16x8` value interpretation).

[MDN InteractiveExample — Wat Demo: q15mulr_sat_s](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/q15mulr_sat_s)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    v128.const i16x8 16384 32767 8192 -32768 16384 16384 0 -16384
    v128.const i16x8 16384 16384 16384  32767 -16384 16384 99  16384

    i16x8.q15mulr_sat_s
    i16x8.extract_lane_s 7
    call $log
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

## Description

The `q15mulr_sat_s` instruction performs a fixed-point multiplication on 8 pairs of Q15-encoded 16-bit signed integers, simultaneously, with rounding and saturation. Such operations are common in audio processing and machine learning, for example FIR/IIR audio filters and neural network inference.

Q15 is a fixed-point number format where a signed 16-bit integer represents a real number in the range −1.0 to 1.0. The value `32767` (`0x7FFF`) is equivalent to `1.0`, and `−32768` (`0x8000`) is equivalent to `−1.0`. Multiplying two Q15 numbers produces a Q30 result stored as a 32-bit integer. To get back to Q15 (16-bit), you shift right by 15.

Specifically, for each of the corresponding lanes of the two `16x8` input values, the `q15mulr_sat_s` instruction:

1. Multiplies the two values together.
2. Rounds the product by adding `0x4000` (`2¹⁴`, or `16384`) to it, which rounds to the nearest integer rather than truncating.
3. Shifts the result right by 15, converting Q30 back to Q15.
4. If needed, saturates the result to clamp it to the range −32768 to 32767 and avoid wrapping. This keeps the result inside the allowable range for the Q15 format.

Let's look at how we arrive at the result of our example `-8192`, which is the value stored in lane 7 of the output value.

1. Lane 7 of the two input values contain `-16384` and `16384`.
2. Multiplying these values together gives the product `-268435456`.
3. Adding the rounding value (`16384`) gives the result `-268419072`.
4. Shifting the result right by 15 gives the final result `-8192`.

## Syntax

```plain
i16x8.q15mulr_sat_s
```

- `i16x8.q15mulr_sat_s`
  - : The `i16x8.q15mulr_sat_s` instruction.

### Type

```plain
[input1, input2] -> [output]
```

- `input1`
  - : The first input value.
- `input2`
  - : The second input value.
- `output`
  - : The output value.

### Binary encoding

| Instruction           | Binary format  | Example text => binary                    |
| --------------------- | -------------- | ----------------------------------------- |
| `i16x8.q15mulr_sat_s` | `0xfd 130:u32` | `i16x8.q15mulr_sat_s` => `0xfd 0x82 0x01` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/q15mulr_sat_s)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/q15mulr_sat_s)
