---
title: 'MDN — sub_sat_u: Wasm SIMD arithmetic instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/sub_sat_u
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f45ec5ff02d22e610f38500a5846c74d561909dcfb36664bf7e1c213ba304c46
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — sub_sat_u: Wasm SIMD arithmetic instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [sub: Wasm numeric instruction](WebAssembly-Reference-Numeric-sub--9aeb6db5f8.md) · [WebAssembly SIMD-specific arithmetic instructions](WebAssembly-Reference-SIMD-arithmetic--ad8f08253e.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/sub_sat_u) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/sub_sat_u/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/sub_sat_u/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.sub_sat_u`

## Reference text

The **`sub_sat_u`** [SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic--ad8f08253e.md) performs a [saturating](https://en.wikipedia.org/wiki/Saturation_arithmetic) subtraction of two unsigned [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations — clamping the output to the range allowed by the value type. Each lane of the output value is the result of subtracting the corresponding lane of the second input from the corresponding lane of the first input.

[MDN InteractiveExample — Wat Demo: sub_sat_u](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/sub_sat_u)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    v128.const i16x8 4 6 16 8 23 65 82 9
    v128.const i16x8 0 25 2 30 2 34 45 80

    i16x8.sub_sat_u
    i16x8.extract_lane_s 7
    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

Saturation means that the output values are clamped to the upper and lower values allowed by the value interpretation instead of wrapping. Allowed output values are:

- `i8x16.sub_sat_u`: `0` to `255` (the full range of an unsigned 8-bit integer)
- `i16x8.sub_sat_u`: `0` to `65,535` (the full range of an unsigned 16-bit integer)

## Syntax

```plain
value_type.sub_sat_u
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `sub_sat_u`:
    - `i8x16`
    - `i16x8`
- `sub_sat_u`
  - : The `sub_sat_u` instruction. Must always be included after the `value_type` and a period (`.`).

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

| Instruction       | Binary format  | Example text => binary                |
| ----------------- | -------------- | ------------------------------------- |
| `i8x16.sub_sat_u` | `0xfd 115:u32` | `i8x16.sub_sat_u` => `0xfd 0x73`      |
| `i16x8.sub_sat_u` | `0xfd 147:u32` | `i16x8.sub_sat_u` => `0xfd 0x93 0x01` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/sub_sat_u)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/sub_sat_u)

## See also

- [`sub`](WebAssembly-Reference-Numeric-sub--9aeb6db5f8.md)
