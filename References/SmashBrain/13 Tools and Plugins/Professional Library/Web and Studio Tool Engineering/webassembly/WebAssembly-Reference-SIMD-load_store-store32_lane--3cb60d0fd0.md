---
title: 'MDN — store32_lane: Wasm SIMD load/store instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store32_lane
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4c0b76eacd66546ba433e5061837fc83b64c8130e4ffae260f66e7ee37efa145
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — store32_lane: Wasm SIMD load/store instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly SIMD load/store instructions](WebAssembly-Reference-SIMD-load_store--e189800d88.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store32_lane) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/load_store/store32_lane/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/load_store/store32_lane/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.store32_lane`

## Reference text

The **`store32_lane`** [SIMD load/store instruction](WebAssembly-Reference-SIMD-load_store--e189800d88.md) stores a specified lane of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) `i32x4` value interpretation at a given memory address.

[MDN InteractiveExample — Wat Demo: store32_lane](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store32_lane)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (memory $memory 1)
  (func $main
    i32.const 0
    v128.const i32x4 1000 2500 4000 5500
    v128.store32_lane 3

    i32.const 0
    v128.load
    i32x4.extract_lane 0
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
v128.store32_lane lane_idx

;; With optional immediate operands
v128.store32_lane mem_idx offset=int align=int lane_idx
```

- `v128.store32_lane`
  - : The `v128.store32_lane` instruction.
- `mem_idx` *[optional]*
  - : An integer representing the memory index, in cases where the module uses multiple memories. The default is `0`.
- `offset=int` *[optional]*
  - : An integer representing a constant number of bytes to add to the address before storing. The default is `0`.
- `align=int` *[optional]*
  - : An integer representing a hint to the Wasm engine about what alignment to expect for the final address. The minimum value is `1` and the default and maximum value is `4`. An `align` value has to be a power of `2`.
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

| Instruction         | Binary format                                           | Example text => binary                                                 |
| ------------------- | ------------------------------------------------------- | ---------------------------------------------------------------------- |
| `v128.store32_lane` | `0xfd 90:u32 mem_idx:u8 offset:u32 align:u32 l:laneidx` | `v128.store32_lane 0 offset=0 align=4 3` => `0xfd 0x5a 0x02 0x00 0x03` |

> [!NOTE]
> While Wasm text format specifies the literal `align` value, the binary equivalent represents the exponent of the formula `2^x` used to calculate the alignment. So for example, `align=1` is equivalent to `0x00` (`2^0`), while `align=4` is equivalent to `0x02` (`2^2`).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store32_lane)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store32_lane)
