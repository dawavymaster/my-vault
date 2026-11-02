---
title: 'MDN — max_s: Wasm SIMD arithmetic instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/max_s
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8eee19a97d69591a94e9328f971b6e84add4f3c97bc0bf7b0d8bd9b785c3c427
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
---

# MDN — max_s: Wasm SIMD arithmetic instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [max: Wasm numeric instruction](WebAssembly-Reference-Numeric-max--010f5caa30.md) · [max_u: Wasm SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic-max_u--b2ddd2e727.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/max_s) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/max_s/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/max_s/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.max_s`

## Reference text

The **`max_s`** instruction compares two [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) signed integer value interpretations and returns a new interpretation with each lane set to the greater of that lane index's value on the two inputs.

[MDN InteractiveExample — Wat Demo: max_s](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/max_s)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    ;; load two v128 i16x8s onto the stack
    v128.const i16x8 10 400 0 86 87 9000 -5 19
    v128.const i16x8 200 20 0 -5 80 9 -6 283

    ;; return a i16x8 containing the greatest values from each input
    i16x8.max_s
    i16x8.extract_lane_s 5 ;; Extract a single lane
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
value_type.max_s
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `max_s`:
    - `i8x16`
    - `i16x8`
    - `i32x4`
- `max_s`
  - : The `max_s` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input1, input2] -> [output]
```

- `input1`
  - : The first input value.
- `input2`
  - : The second input value.
- `output`
  - : The output value. A new `v128` of the same type as the inputs, with each lane set to the greater of that lane index's value on the two inputs.

### Binary encoding

| Instruction   | Binary format  | Example text => binary            |
| ------------- | -------------- | --------------------------------- |
| `i8x16.max_s` | `0xfd 120:u32` | `i8x16.max_s` => `0xfd 0x78`      |
| `i16x8.max_s` | `0xfd 152:u32` | `i16x8.max_s` => `0xfd 0x98 0x01` |
| `i32x4.max_s` | `0xfd 184:u32` | `i32x4.max_s` => `0xfd 0xb8 0x01` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/max_s)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/max_s)

## See also

- [`max`](WebAssembly-Reference-Numeric-max--010f5caa30.md)
- [`max_u`](WebAssembly-Reference-SIMD-arithmetic-max_u--b2ddd2e727.md)
