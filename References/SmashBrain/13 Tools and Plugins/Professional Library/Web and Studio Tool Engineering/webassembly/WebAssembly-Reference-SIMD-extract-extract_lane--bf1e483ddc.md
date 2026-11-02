---
title: 'MDN — extract_lane: Wasm SIMD extract instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/extract/extract_lane
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a9c89c3722fe48f8384f73f4e01af80b6fdb198d0c807d2bdfe4dc0eddfbc433
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — extract_lane: Wasm SIMD extract instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [replace_lane: Wasm SIMD conversion instruction](WebAssembly-Reference-SIMD-conversion-replace_lane--3fcd96e078.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/extract/extract_lane) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/extract/extract_lane/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/extract/extract_lane/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.extract_lane`

## Reference text

The **`extract_lane`** [SIMD extract instruction](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/extract) extracts the value contained within the specified lane of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretation.

[MDN InteractiveExample — Wat Demo: extract_lane](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/extract/extract_lane)

```wat interactive-example
(module
  (import "console" "log" (func $log (param f32)))
  (func $main
    ;; load two SIMD values onto the stack
    (v128.const f32x4 0x9 0xa 0xb 0xc)
    (v128.const f32x4 0x10 0x11 0x12 0x13)

    f32x4.add ;; add the two values
    f32x4.extract_lane 0 ;; Extract a float value from the result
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
value_type.extract_lane
```

- `value_type`
  - : The type of value the instruction is being run on. The following [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations support `extract_lane`:
    - `i32x4`
    - `i64x2`
    - `f32x4`
    - `f64x2`
- `extract_lane`
  - : The `extract_lane` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input, lane] -> [output]
```

- `input`
  - : The `v128` value interpretation you want to extract a lane from.
- `lane`
  - : The index of the lane whose value you wish to extract, for example `0`.
- `output`
  - : The value extracted from the lane.

### Binary encoding

| Instruction          | Binary format            | Example text => binary                     |
| -------------------- | ------------------------ | ------------------------------------------ |
| `i32x4.extract_lane` | `0xfd 27:u32 l:lane_idx` | `i32x4.extract_lane 3` => `0xfd 0x1b 0x03` |
| `i64x2.extract_lane` | `0xfd 29:u32 l:lane_idx` | `i64x2.extract_lane 1` => `0xfd 0x1d 0x01` |
| `f32x4.extract_lane` | `0xfd 31:u32 l:lane_idx` | `f32x4.extract_lane 3` => `0xfd 0x1f 0x03` |
| `f64x2.extract_lane` | `0xfd 33:u32 l:lane_idx` | `f64x2.extract_lane 1` => `0xfd 0x21 0x01` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/extract/extract_lane)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/extract/extract_lane)

## See also

- [`replace_lane`](WebAssembly-Reference-SIMD-conversion-replace_lane--3fcd96e078.md)
