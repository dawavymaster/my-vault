---
title: 'MDN — pmin: Wasm SIMD arithmetic instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/pmin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 05f39a4fa90785c8db399205cc84de20498d0f5d46603b9e546cb802697202fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — pmin: Wasm SIMD arithmetic instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [min: Wasm numeric instruction](WebAssembly-Reference-Numeric-min--17fb482867.md) · [min_s: Wasm SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic-min_s--16a2097038.md) · [min_u: Wasm SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic-min_u--b7d4689837.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/pmin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/pmin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/pmin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.pmin`

## Reference text

The **`pmin`** instruction compares two [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) floating point value interpretations and returns a new interpretation with each output lane set to the smaller of the corresponding input lanes. It is defined as `b < a ? b : a`, meaning that NaN in the first operand propagates to the output but NaN in the second operand does not — unlike [`min`](WebAssembly-Reference-Numeric-min--17fb482867.md), which propagates NaN from either operand.

[MDN InteractiveExample — Wat Demo: pmin](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/pmin)

```wat interactive-example
(module
  (import "console" "log" (func $log (param f32)))
  (func $main
    ;; load two v128 f32x4s onto the stack
    v128.const f32x4 52.6 101.2 78.0 9.9
    v128.const f32x4 51.9 102.0 78.1 -0.9

    ;; return a f32x4 containing the smallest values from each input lane
    f32x4.pmin
    f32x4.extract_lane 3 ;; Extract a single lane
    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
const url = "{%wasm-url%}";
await WebAssembly.instantiateStreaming(fetch(url), { console });
```

## Syntax

```plain
value_type.pmin
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `pmin`:
    - `f32x4`
    - `f64x2`
- `pmin`
  - : The `pmin` instruction. Must always be included after the `value_type` and a period (`.`).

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

| Instruction  | Binary format  | Example text => binary           |
| ------------ | -------------- | -------------------------------- |
| `f32x4.pmin` | `0xfd 234:u32` | `f32x4.pmin` => `0xfd 0xea 0x01` |
| `f64x2.pmin` | `0xfd 246:u32` | `f64x2.pmin` => `0xfd 0xf6 0x01` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/pmin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/pmin)

## See also

- [`min`](WebAssembly-Reference-Numeric-min--17fb482867.md)
- [`min_s`](WebAssembly-Reference-SIMD-arithmetic-min_s--16a2097038.md)
- [`min_u`](WebAssembly-Reference-SIMD-arithmetic-min_u--b7d4689837.md)
