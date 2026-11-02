---
title: 'MDN — trunc_sat_f32x4_s: Wasm SIMD conversion instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/trunc_sat_f32x4_s
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e70749430abd59c35a556824ba156ae697ea9e3bf509073dac7a74ab92c7b8f5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
---

# MDN — trunc_sat_f32x4_s: Wasm SIMD conversion instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NaN](../web-javascript/Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [WebAssembly SIMD conversion instructions](WebAssembly-Reference-SIMD-conversion--c748dd9087.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/trunc_sat_f32x4_s) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/conversion/trunc_sat_f32x4_s/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/conversion/trunc_sat_f32x4_s/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.trunc_sat_f32x4_s`

## Reference text

The **`trunc_sat_f32x4_s`** [SIMD conversion instruction](WebAssembly-Reference-SIMD-conversion--c748dd9087.md) performs a [saturating](https://en.wikipedia.org/wiki/Saturation_arithmetic) conversion of the lanes of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) `f32x4` value interpretation into a signed `i32x4` value interpretation, clamping the output to the range allowed by the value type.

Saturation means that the output values are clamped to the upper and lower values allowed by the value interpretation. Allowed output values are `−2,147,483,648` to `2,147,483,647` (the full range of a signed 32-bit integer). [NaN](../web-javascript/Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) values are converted to `0`.

[MDN InteractiveExample — Wat Demo: trunc_sat_f32x4_s](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/trunc_sat_f32x4_s)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    v128.const f32x4 1300.5 60.4 0.5 780000.4

    i32x4.trunc_sat_f32x4_s
    i32x4.extract_lane 2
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
value_type.trunc_sat_f32x4_s
```

- `value_type`
  - : The type of value the instruction is being run on. The following [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations support `trunc_sat_f32x4_s`:
    - `i32x4`
- `trunc_sat_f32x4_s`
  - : The `trunc_sat_f32x4_s` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input] -> [output]
```

- `input`
  - : The input `v128` `f32x4` value interpretation.
- `output`
  - : The output `v128` `i32x4` value interpretation.

### Binary encoding

| Instruction               | Binary format  | Example text => binary                        |
| ------------------------- | -------------- | --------------------------------------------- |
| `i32x4.trunc_sat_f32x4_s` | `0xfd 248:u32` | `i32x4.trunc_sat_f32x4_s` => `0xfd 0xf8 0x01` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/trunc_sat_f32x4_s)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/trunc_sat_f32x4_s)
