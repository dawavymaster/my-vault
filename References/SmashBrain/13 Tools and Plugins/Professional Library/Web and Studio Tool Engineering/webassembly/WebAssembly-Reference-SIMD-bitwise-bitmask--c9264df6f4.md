---
title: 'MDN — bitmask: Wasm SIMD bitwise instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/bitmask
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 35330c03446820a7dfd898b0430bdd37d83b555d476ac50c7b955e58e3a6c46a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 304
---

# MDN — bitmask: Wasm SIMD bitwise instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly SIMD-specific bitwise instructions](WebAssembly-Reference-SIMD-bitwise--bde06699cd.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/bitmask) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/bitwise/bitmask/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/bitwise/bitmask/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.bitmask`

## Reference text

The **`bitmask`** [SIMD bitwise instruction](WebAssembly-Reference-SIMD-bitwise--bde06699cd.md) inspects the **most significant bit** (MSB) of each lane of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretation. This is the sign bit if the lane is treated as signed. The instruction's output value is equal to all of those bits collected into a single `i32`, with lane 0's MSB in bit 0 of the result, lane 1's MSB in bit 1, and so on.

> [!NOTE]
> For `i8x16.bitmask`, an MSB of `1` means the lane value is greater than or equal to 128 (negative if signed), while an MSB of `0` means the value is less than 128. For wider lane types the threshold is correspondingly larger: 32768 for `i16x8`, 2147483648 for `i32x4`.

[MDN InteractiveExample — Wat Demo: bitmask](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/bitmask)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    v128.const i8x16 10 23 45 6 90 1 12 120 0 78 89 13 240 51 62 0
    i8x16.bitmask

    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

In the above example, only lane `12` of the `i8x16` value has a value of greater than or equal to `128` (`240`, to be exact), so its MSB is `1`. All other byte's MSBs are set to `0`.

The output `i32` is therefore equal to:

`0000 0001 0000 0000 0000`

(only bit `12` is set to `1`).

The example's output value is `4096`, which is the decimal equivalent of the above binary pattern.

## Syntax

```plain
value_type.bitmask
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `bitmask`:
    - `i8x16`
    - `i16x8`
    - `i32x4`
    - `i64x2`
- `bitmask`
  - : The `bitmask` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input] -> [output]
```

- `input`
  - : The input `v128` value interpretation.
- `output`
  - : The output `i32` value.

### Binary encoding

| Instruction     | Binary format  | Example text => binary              |
| --------------- | -------------- | ----------------------------------- |
| `i8x16.bitmask` | `0xfd 100:u32` | `i8x16.bitmask` => `0xfd 0x64`      |
| `i16x8.bitmask` | `0xfd 132:u32` | `i16x8.bitmask` => `0xfd 0x84 0x01` |
| `i32x4.bitmask` | `0xfd 164:u32` | `i32x4.bitmask` => `0xfd 0xa4 0x01` |
| `i64x2.bitmask` | `0xfd 196:u32` | `i64x2.bitmask` => `0xfd 0xc4 0x01` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/bitmask)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/bitmask)
