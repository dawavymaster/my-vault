---
title: 'MDN — store8_lane: Wasm SIMD load/store instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store8_lane
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aded82656cfa5e2ef090d223f10e55e67f5a1ea2f7e94b153a57adc2e2022832
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 237
---

# MDN — store8_lane: Wasm SIMD load/store instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly SIMD load/store instructions](WebAssembly-Reference-SIMD-load_store--e189800d88.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store8_lane) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/load_store/store8_lane/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/load_store/store8_lane/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.store8_lane`

## Reference text

The **`store8_lane`** [SIMD load/store instruction](WebAssembly-Reference-SIMD-load_store--e189800d88.md) stores a specified lane of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) `i8x16` value interpretation at a given memory address.

[MDN InteractiveExample — Wat Demo: store8_lane](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store8_lane)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (memory $memory 1)
  (func $main
    i32.const 0
    v128.const i8x16 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27
    v128.store8_lane 15

    i32.const 0
    v128.load
    i8x16.extract_lane_u 0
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
v128.store8_lane lane_idx

;; With optional immediate operands
v128.store8_lane mem_idx offset=int align=int lane_idx
```

- `v128.store8_lane`
  - : The `v128.store8_lane` instruction.
- `mem_idx` *[optional]*
  - : An integer representing the memory index, in cases where the module uses multiple memories. The default is `0`.
- `offset=int` *[optional]*
  - : An integer representing a constant number of bytes to add to the address before storing. The default is `0`.
- `align=int` *[optional]*
  - : An integer representing a hint to the Wasm engine about what alignment to expect for the final address. The minimum value is `1` and the default and maximum value is `1`. An `align` value has to be a power of `2`.
- `lane_idx`
  - : The index of the lane whose value you want to store.

### Type

```plain
[memory_address, input] -> []
```

- `memory_address`
  - : An integer representing the memory address to store the `input` at.
- `input`
  - : The `v128` type from which to extract a lane value to store.

### Binary encoding

| Instruction        | Binary format                                           | Example text => binary                                                 |
| ------------------ | ------------------------------------------------------- | ---------------------------------------------------------------------- |
| `v128.store8_lane` | `0xfd 88:u32 mem_idx:u8 offset:u32 align:u32 l:laneidx` | `v128.store8_lane 0 offset=0 align=1 15` => `0xfd 0x58 0x00 0x00 0x0f` |

> [!NOTE]
> While Wasm text format specifies the literal `align` value, the binary equivalent represents the exponent of the formula `2^x` used to calculate the alignment. So for example, `align=1` is equivalent to `0x00` (`2^0`).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store8_lane)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store8_lane)
