---
title: 'MDN — load32_lane: Wasm SIMD load/store instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/load32_lane
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 35f7c65d9fb6b2b9256baf76a2b8f6f1a93f736b88af24e2a2b408c58b02fd3b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 249
---

# MDN — load32_lane: Wasm SIMD load/store instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly SIMD load/store instructions](WebAssembly-Reference-SIMD-load_store--e189800d88.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/load32_lane) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/load_store/load32_lane/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/load_store/load32_lane/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.load32_lane`

## Reference text

The **`load32_lane`** [SIMD load/store instruction](WebAssembly-Reference-SIMD-load_store--e189800d88.md) loads a single value from a given memory address into the specified lane of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) type `i32x4` value interpretation.

[MDN InteractiveExample — Wat Demo: load32_lane](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/load32_lane)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (memory $memory 1)
  (data (i32.const 0) "\01\02\03\04\05\06\07\08\09\0a\0b\0c\0d\0e\0f\00\01\02\03")
  (func $main
    i32.const 0
    v128.const i32x4 216 830 6 9000
    v128.load32_lane 3
    i32x4.extract_lane 3
    call $log
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

## Syntax

```plain
;; Common usage
v128.load32_lane lane_value

;; With optional immediate operands
v128.load32_lane mem_idx offset=int align=int lane_value
```

- `v128.load32_lane`
  - : The `v128.load32_lane` instruction.
- `mem_idx` *[optional]*
  - : An integer representing the memory index, in cases where the module uses multiple memories. The default is `0`.
- `offset=int` *[optional]*
  - : An integer representing a constant number of bytes to add to the memory address before loading. The default is `0`.
- `align=int` *[optional]*
  - : An integer representing a hint to the Wasm engine about what alignment to expect for the final address. The minimum value is `1` and the default and maximum value is `4`. An `align` value has to be a power of `2`.
- `lane_value`
  - : The lane to load a value into.

### Type

```plain
[memory_address, input] -> [output]
```

- `memory_address`
  - : An integer representing the memory address to load from.
- `input`
  - : The input `v128` type `i32x4` value interpretation.
- `output`
  - : The output `v128` type `i32x4` value interpretation.

### Binary encoding

| Instruction        | Binary format                                             | Example text => binary                                                |
| ------------------ | --------------------------------------------------------- | --------------------------------------------------------------------- |
| `v128.load32_lane` | `0xFD 86:u32 mem_idx:u8 offset:u32 align:u32 lane_idx:u8` | `v128.load32_lane 0 offset=0 align=4 3` => `0xfd 0x56 0x02 0x00 0x03` |

> [!NOTE]
> While Wasm text format specifies the literal `align` value, the binary equivalent represents the exponent of the formula `2^x` used to calculate the alignment. So for example, `align=1` is equivalent to `0x00` (`2^0`), while `align=4` is equivalent to `0x02` (`2^2`).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/load32_lane)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/load32_lane)
