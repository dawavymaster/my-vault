---
title: 'MDN — swizzle: Wasm SIMD conversion instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/swizzle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd832a40fb657e3c97dab041b13b80b94f03560864f109c072061faddd10e346
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
---

# MDN — swizzle: Wasm SIMD conversion instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly SIMD conversion instructions](WebAssembly-Reference-SIMD-conversion--c748dd9087.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/swizzle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/conversion/swizzle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/conversion/swizzle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.swizzle`

## Reference text

The **`swizzle`** [SIMD conversion instruction](WebAssembly-Reference-SIMD-conversion--c748dd9087.md) returns a new [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value with its lane values selected from an input `v128` value, determined by indices provided in a second input `v128`.

[MDN InteractiveExample — Wat Demo: swizzle](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/swizzle)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    v128.const i8x16 10 23 56 15 25 29 92 45 36 4 78 12 34 25 72 82
    v128.const i8x16 0 2 5 7 3 5 9 2 4 6 1 7 0 3 5 1
    i8x16.swizzle

    i8x16.extract_lane_u 6
    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

In the above example, we extract and log the value at index position 6 of the `swizzle` instruction output value. This will be `4`, because the swizzle instruction has selected the value at index position 9 of the input value to be put at index position 6 of the output value.

## Syntax

```plain
value_type.swizzle
```

- `value_type`
  - : The type of value the instruction is being run on. The following [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations support `swizzle`:
    - `i8x16`
- `swizzle`
  - : The `swizzle` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input, indices] -> [output]
```

- `input`
  - : The input `v128` `i8x16` value interpretation.
- `indices`
  - : The `v128` value containing the indices you want to use to select which values should be taken from the input value and included in the output. In each case, the index number represents the index position to take from the input value, and the position of the index represents the position it should appear in the `output` value.

    These values must be between `0` and `15`, inclusive. For indices outside this range, the resulting lanes will be initialized to `0`.

- `output`
  - : The output `v128` value interpretation.

### Binary encoding

| Instruction     | Binary format | Example text => binary         |
| --------------- | ------------- | ------------------------------ |
| `i8x16.swizzle` | `0xfd 14:u32` | `i8x16.swizzle` => `0xfd 0x0e` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/swizzle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/swizzle)
