---
title: 'MDN — extmul_high_i8x16_s: Wasm SIMD arithmetic instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i8x16_s
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f3bef46705a84c0179e3349a38044038842505f4fcbef53e203ca356bf1a8e74
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — extmul_high_i8x16_s: Wasm SIMD arithmetic instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [mul: Wasm numeric instruction](WebAssembly-Reference-Numeric-mul--9211e922c5.md) · [WebAssembly SIMD-specific arithmetic instructions](WebAssembly-Reference-SIMD-arithmetic--ad8f08253e.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i8x16_s) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/extmul_high_i8x16_s/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/extmul_high_i8x16_s/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.extmul_high_i8x16_s`

## Reference text

The **`extmul_high_i8x16_s`** [SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic--ad8f08253e.md) takes lanes 8–15 of two signed [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) `i8x16` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i16x8` value interpretation.

[MDN InteractiveExample — Wat Demo: extmul_high_i8x16_s](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i8x16_s)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    v128.const i8x16 2 2 2 2 2 2 2 2 3 3 3 3 3 3 3 3
    v128.const i8x16 4 4 4 4 4 4 4 4 5 5 5 5 5 5 5 5

    i16x8.extmul_high_i8x16_s
    i16x8.extract_lane_s 7
    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

In the above example, lanes 8–15 of the two `i8x16` input values are multiplied together and the products output as an `i16x8`. Lane `8` of the first input is multiplied by lane `8` of the second input, and the product becomes lane `0` of the output, and so on. As a result, each lane of the output contains the value `15` (`3 * 5`).

The `extmul_high_i8x16_s` instruction is a more performant equivalent to passing the results of two [`extend_high_i8x16_s`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_high_i8x16_s) instructions into a [`mul`](WebAssembly-Reference-Numeric-mul--9211e922c5.md) instruction.

In other words:

```wat
(i16x8.extmul_high_i8x16_s
  (input1)
  (input2)
)
```

is equivalent to

```wat
(i16x8.mul
  (i16x8.extend_high_i8x16_s
    (input1)
  )
  (i16x8.extend_high_i8x16_s
    (input2)
  )
)
```

## Syntax

```plain
i16x8.extmul_high_i8x16_s
```

- `i16x8.extmul_high_i8x16_s`
  - : The `i16x8.extmul_high_i8x16_s` instruction.

### Type

```plain
[input1, input2] -> [output]
```

- `input1`
  - : The first input `v128` `i8x16` value interpretation.
- `input2`
  - : The second input `v128` `i8x16` value interpretation.
- `output`
  - : The output `v128` `i16x8` value interpretation.

### Binary encoding

| Instruction                 | Binary format  | Example text => binary                          |
| --------------------------- | -------------- | ----------------------------------------------- |
| `i16x8.extmul_high_i8x16_s` | `0xfd 157:u32` | `i16x8.extmul_high_i8x16_s` => `0xfd 0x9d 0x01` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i8x16_s)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i8x16_s)
