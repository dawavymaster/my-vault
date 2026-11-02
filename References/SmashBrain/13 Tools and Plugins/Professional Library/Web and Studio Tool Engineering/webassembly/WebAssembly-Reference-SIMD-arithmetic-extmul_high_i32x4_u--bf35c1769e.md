---
title: 'MDN — extmul_high_i32x4_u: Wasm SIMD arithmetic instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i32x4_u
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 60d9da04f528135ed927c05c74b438d8a90b92cbd4e43dba7ee5f728da27ff75
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — extmul_high_i32x4_u: Wasm SIMD arithmetic instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [mul: Wasm numeric instruction](WebAssembly-Reference-Numeric-mul--9211e922c5.md) · [WebAssembly SIMD-specific arithmetic instructions](WebAssembly-Reference-SIMD-arithmetic--ad8f08253e.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i32x4_u) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/extmul_high_i32x4_u/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/extmul_high_i32x4_u/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.extmul_high_i32x4_u`

## Reference text

The **`extmul_high_i32x4_u`** [SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic--ad8f08253e.md) takes lanes 2–3 of two unsigned [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) `i32x4` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i64x2` value interpretation.

[MDN InteractiveExample — Wat Demo: extmul_high_i32x4_u](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i32x4_u)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i64)))
  (func $main
    v128.const i32x4 25 25 50 50
    v128.const i32x4 20 20 40 40

    i64x2.extmul_high_i32x4_u
    i64x2.extract_lane 1
    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

In the above example, lanes 2–3 of the two `i32x4` input values are multiplied together and the products output as an `i64x2`. Lane `2` of the first input is multiplied by lane `2` of the second input, and the product becomes lane `0` of the output, and so on. As a result, each lane of the output contains the value `2000` (`50 * 40`).

The `extmul_high_i32x4_u` instruction is a more performant equivalent to passing the results of two [`extend_high_i32x4_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_high_i32x4_u) instructions into a [`mul`](WebAssembly-Reference-Numeric-mul--9211e922c5.md) instruction.

In other words:

```wat
(i64x2.extmul_high_i32x4_u
  (input1)
  (input2)
)
```

is equivalent to

```wat
(i64x2.mul
  (i64x2.extend_high_i32x4_u
    (input1)
  )
  (i64x2.extend_high_i32x4_u
    (input2)
  )
)
```

## Syntax

```plain
i64x2.extmul_high_i32x4_u
```

- `i64x2.extmul_high_i32x4_u`
  - : The `i64x2.extmul_high_i32x4_u` instruction.

### Type

```plain
[input1, input2] -> [output]
```

- `input1`
  - : The first input `v128` `i32x4` value interpretation.
- `input2`
  - : The second input `v128` `i32x4` value interpretation.
- `output`
  - : The output `v128` `i64x2` value interpretation.

### Binary encoding

| Instruction                 | Binary format  | Example text => binary                          |
| --------------------------- | -------------- | ----------------------------------------------- |
| `i64x2.extmul_high_i32x4_u` | `0xfd 223:u32` | `i64x2.extmul_high_i32x4_u` => `0xfd 0xdf 0x01` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i32x4_u)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i32x4_u)
