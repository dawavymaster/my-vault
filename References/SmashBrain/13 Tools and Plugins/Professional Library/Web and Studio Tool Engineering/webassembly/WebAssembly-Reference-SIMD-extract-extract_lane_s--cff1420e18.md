---
title: 'MDN — extract_lane_s: Wasm SIMD extract instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/extract/extract_lane_s
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f2b96c07316fb97bc9c1833068fe547d6026ba6403f9c969d3bc7252361676a0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — extract_lane_s: Wasm SIMD extract instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [extract_lane: Wasm SIMD extract instruction](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/extract/extract_lane_s) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/extract/extract_lane_s/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/extract/extract_lane_s/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.extract_lane_s`

## Reference text

The **`extract_lane_s`** [SIMD extract instruction](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/extract) extracts the value contained within the specified lane of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretation as a signed integer.

[MDN InteractiveExample — Wat Demo: extract_lane_s](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/extract/extract_lane_s)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    ;; load a SIMD value onto the stack
    (v128.const i16x8 1 0 -2 -1 -4 -2 -2 3)

    i16x8.extract_lane_s 6 ;; Extract a scalar value from the result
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
value_type.extract_lane_s
```

- `value_type`
  - : The type of value the instruction is being run on. The following [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations support `extract_lane_s`:
    - `i8x16`
    - `i16x8`
- `extract_lane_s`
  - : The `extract_lane_s` instruction. Must always be included after the `value_type` and a period (`.`).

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

| Instruction            | Binary format            | Example text => binary                        |
| ---------------------- | ------------------------ | --------------------------------------------- |
| `i8x16.extract_lane_s` | `0xfd 21:u32 l:lane_idx` | `i8x16.extract_lane_s 11` => `0xfd 0x15 0x0b` |
| `i16x8.extract_lane_s` | `0xfd 24:u32 l:lane_idx` | `i16x8.extract_lane_s 7` => `0xfd 0x18 0x07`  |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/extract/extract_lane_s)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/extract/extract_lane_s)

## See also

- [`extract_lane`](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md)
