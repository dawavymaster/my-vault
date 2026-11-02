---
title: 'MDN — trunc_sat_f64x2_u_zero: Wasm SIMD conversion instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/trunc_sat_f64x2_u_zero
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a8325075ef1cbbb5055d5f71a1f3c3344b92a5d138567b4eac2c453f9abf6942
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — trunc_sat_f64x2_u_zero: Wasm SIMD conversion instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NaN](../web-javascript/Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [WebAssembly SIMD conversion instructions](WebAssembly-Reference-SIMD-conversion--c748dd9087.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/trunc_sat_f64x2_u_zero) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/conversion/trunc_sat_f64x2_u_zero/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/conversion/trunc_sat_f64x2_u_zero/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.trunc_sat_f64x2_u_zero`

## Reference text

The **`trunc_sat_f64x2_u_zero`** [SIMD conversion instruction](WebAssembly-Reference-SIMD-conversion--c748dd9087.md) performs a [saturating](https://en.wikipedia.org/wiki/Saturation_arithmetic) conversion of the lanes of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) `f64x2` value interpretation into an unsigned `i32x4` value interpretation, clamping the output to the range allowed by the value type. The two higher lanes of the result are initialized to zero.

Saturation means that the output values are clamped to the upper and lower values allowed by the value interpretation. Allowed output values are `0` to `4,294,967,295` (the full range of an unsigned 32-bit integer). [NaN](../web-javascript/Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) values are converted to `0`.

[MDN InteractiveExample — Wat Demo: trunc_sat_f64x2_u_zero](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/trunc_sat_f64x2_u_zero)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    v128.const f64x2 1345400000.9 90000000000.5

    i32x4.trunc_sat_f64x2_u_zero
    i32x4.extract_lane 1
    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

## Syntax

```plain
value_type.trunc_sat_f64x2_u_zero
```

- `value_type`
  - : The type of value the instruction is being run on. The following [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations support `trunc_sat_f64x2_u_zero`:
    - `i32x4`
- `trunc_sat_f64x2_u_zero`
  - : The `trunc_sat_f64x2_u_zero` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input] -> [output]
```

- `input`
  - : The input `v128` `f64x2` value interpretation.
- `output`
  - : The output `v128` `i32x4` value interpretation.

### Binary encoding

| Instruction                    | Binary format  | Example text => binary                             |
| ------------------------------ | -------------- | -------------------------------------------------- |
| `i32x4.trunc_sat_f64x2_u_zero` | `0xfd 253:u32` | `i32x4.trunc_sat_f64x2_u_zero` => `0xfd 0xfd 0x01` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/trunc_sat_f64x2_u_zero)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/trunc_sat_f64x2_u_zero)
