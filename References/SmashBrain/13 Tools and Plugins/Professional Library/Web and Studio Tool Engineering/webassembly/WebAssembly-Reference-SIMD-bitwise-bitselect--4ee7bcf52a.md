---
title: 'MDN — bitselect: Wasm SIMD bitwise instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/bitselect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 51c93aeee5c7d3633d985c478e0ffae27da2f661e0c61368e4cb9e90f076990c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
---

# MDN — bitselect: Wasm SIMD bitwise instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly SIMD-specific bitwise instructions](WebAssembly-Reference-SIMD-bitwise--bde06699cd.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/bitselect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/bitwise/bitselect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/bitwise/bitselect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.bitselect`

## Reference text

The **`bitselect`** [SIMD bitwise instruction](WebAssembly-Reference-SIMD-bitwise--bde06699cd.md) takes three [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) values as inputs — two inputs and a mask value — and returns a new `v128` value with each byte calculated using the formula `output = (input1 AND mask) OR (input2 AND NOT mask)`.

[MDN InteractiveExample — Wat Demo: bitselect](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/bitselect)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    v128.const i8x16 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
    v128.const i8x16 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15
    v128.const i8x16 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6
    v128.bitselect

    i8x16.extract_lane_u 15
    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

In the above example, we've set all input value lanes to the same value for simplicity. Walking through how the output value (`9`) is calculated, using the formula `output = (input1 AND mask) OR (input2 AND NOT mask)`:

1. The first input is `1`, which is `0 0 0 0 0 0 0 1` in binary.
2. The second input is `15`, which is `0 0 0 0 1 1 1 1` in binary.
3. The mask is `6`, which is `0 0 0 0 0 1 1 0` in binary.
4. `input1 AND mask` is calculated as follows:
   ```plain
   input1           0 0 0 0 0 0 0 1
   mask             0 0 0 0 0 1 1 0
   input1 AND mask  0 0 0 0 0 0 0 0
   ```
5. `input2 AND NOT mask` is calculated as follows:
   ```plain
   input2               0 0 0 0 1 1 1 1
   NOT mask             1 1 1 1 1 0 0 1
   input2 AND NOT mask  0 0 0 0 1 0 0 1
   ```
6. We then OR the two results from steps 4. and 5.:
   ```plain
   result1  0 0 0 0 0 0 0 0
   result2  0 0 0 0 1 0 0 1
   OR       0 0 0 0 1 0 0 1
   ```

`0 0 0 0 1 0 0 1` is the binary equivalent of `9`.

## Syntax

```plain
v128.bitselect
```

- `v128.bitselect`
  - : The `v128.bitselect` instruction.

### Type

```plain
[input1, input2, mask] -> [output]
```

- `input1`
  - : The first input `v128` value interpretation.
- `input2`
  - : The second input `v128` value interpretation.
- `mask`
  - : The mask `v128` value interpretation.
- `output`
  - : The output `v128` value interpretation.

### Binary encoding

| Instruction      | Binary format | Example text => binary          |
| ---------------- | ------------- | ------------------------------- |
| `v128.bitselect` | `0xfd 82:u32` | `v128.bitselect` => `0xfd 0x52` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/bitselect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/bitselect)
