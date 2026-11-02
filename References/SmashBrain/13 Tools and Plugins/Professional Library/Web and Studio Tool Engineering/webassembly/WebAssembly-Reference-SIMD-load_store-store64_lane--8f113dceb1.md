---
title: 'MDN — store64_lane: Wasm SIMD load/store instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store64_lane
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9d7e8e81444f05d9ca94f5e27f46cec5d5d07f4cc8293646af942367567feedb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — store64_lane: Wasm SIMD load/store instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly SIMD load/store instructions](WebAssembly-Reference-SIMD-load_store--e189800d88.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store64_lane) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/load_store/store64_lane/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/load_store/store64_lane/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.store64_lane`

## Reference text

The **`store64_lane`** [SIMD load/store instruction](WebAssembly-Reference-SIMD-load_store--e189800d88.md) stores a specified lane of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) `i64x2` value interpretation at a given memory address.

[MDN InteractiveExample — Wat Demo: store64_lane](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store64_lane)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i64)))
  (memory $memory 1)
  (func $main
    i32.const 0
    v128.const i64x2 8000001 16000001
    v128.store64_lane 1

    i32.const 0
    v128.load
    i64x2.extract_lane 0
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
v128.store64_lane lane_idx

;; With optional immediate operands
v128.store64_lane mem_idx offset=int align=int lane_idx
```

- `v128.store64_lane`
  - : The `v128.store64_lane` instruction.
- `mem_idx` *[optional]*
  - : An integer representing the memory index, in cases where the module uses multiple memories. The default is `0`.
- `offset=int` *[optional]*
  - : An integer representing a constant number of bytes to add to the address before storing. The default is `0`.
- `align=int` *[optional]*
  - : An integer representing a hint to the Wasm engine about what alignment to expect for the final address. The minimum value is `1` and the default and maximum value is `8`. An `align` value has to be a power of `2`.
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
| `v128.store64_lane` | `0xfd 91:u32 mem_idx:u8 offset:u32 align:u32 l:laneidx` | `v128.store64_lane 0 offset=0 align=8 1` => `0xfd 0x5b 0x03 0x00 0x01` |

> [!NOTE]
> While Wasm text format specifies the literal `align` value, the binary equivalent represents the exponent of the formula `2^x` used to calculate the alignment. So for example, `align=1` is equivalent to `0x00` (`2^0`), while `align=8` is equivalent to `0x03` (`2^3`).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store64_lane)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store/store64_lane)
