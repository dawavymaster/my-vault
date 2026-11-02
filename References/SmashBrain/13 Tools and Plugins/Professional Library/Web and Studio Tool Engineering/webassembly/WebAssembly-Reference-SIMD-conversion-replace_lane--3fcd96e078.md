---
title: 'MDN — replace_lane: Wasm SIMD conversion instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/replace_lane
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 95162205c9815e054b3e7ad7ecab00caac847263058d5155c7e66fbb65a3c1f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — replace_lane: Wasm SIMD conversion instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly SIMD conversion instructions](WebAssembly-Reference-SIMD-conversion--c748dd9087.md) · [extract_lane: Wasm SIMD extract instruction](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/replace_lane) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/conversion/replace_lane/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/conversion/replace_lane/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.replace_lane`

## Reference text

The **`replace_lane`** [SIMD conversion instruction](WebAssembly-Reference-SIMD-conversion--c748dd9087.md) replaces the specified lane of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretation with a new value and returns the resulting `v128` value interpretation.

[MDN InteractiveExample — Wat Demo: replace_lane](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/replace_lane)

```wat interactive-example
(module
  (import "console" "log" (func $log (param f64)))
  (func $main
    v128.const f64x2 1200000 3456789
    f64.const 777777

    f64x2.replace_lane 1
    f64x2.extract_lane 1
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
value_type.replace_lane index
```

- `value_type`
  - : The type of value the instruction is being run on. The following [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations support `replace_lane`:
    - `i8x16`
    - `i16x8`
    - `i32x4`
    - `i64x2`
    - `f32x4`
    - `f64x2`
- `replace_lane`
  - : The `replace_lane` instruction. Must always be included after the `value_type` and a period (`.`).
- `index`
  - : The index of the lane that you want to replace.

### Type

```plain
[input, replace_value] -> [output]
```

- `input`
  - : The input `v128` value interpretation.
- `replace_value`
  - : The value that you want to replace the lane with.
- `output`
  - : The output `v128` value interpretation.

### Binary encoding

| Instruction          | Binary format            | Example text => binary                     |
| -------------------- | ------------------------ | ------------------------------------------ |
| `i8x16.replace_lane` | `0xfd 23:u32 l:lane_idx` | `i8x16.replace_lane 3` => `0xfd 0x17 0x03` |
| `i16x8.replace_lane` | `0xfd 26:u32 l:lane_idx` | `i16x8.replace_lane 3` => `0xfd 0x1a 0x03` |
| `i32x4.replace_lane` | `0xfd 28:u32 l:lane_idx` | `i32x4.replace_lane 3` => `0xfd 0x1c 0x03` |
| `i64x2.replace_lane` | `0xfd 30:u32 l:lane_idx` | `i64x2.replace_lane 1` => `0xfd 0x1e 0x01` |
| `f32x4.replace_lane` | `0xfd 32:u32 l:lane_idx` | `f32x4.replace_lane 3` => `0xfd 0x20 0x03` |
| `f64x2.replace_lane` | `0xfd 34:u32 l:lane_idx` | `f64x2.replace_lane 1` => `0xfd 0x22 0x01` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/replace_lane)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/replace_lane)

## See also

- [`extract_lane`](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md)
