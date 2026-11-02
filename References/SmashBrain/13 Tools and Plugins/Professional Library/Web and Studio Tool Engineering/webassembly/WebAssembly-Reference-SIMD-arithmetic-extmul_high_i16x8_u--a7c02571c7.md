---
title: 'MDN — extmul_high_i16x8_u: Wasm SIMD arithmetic instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i16x8_u
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d57c2df11c70b4b4f23acf1e3edc225b7509707504fc0f41142f067e69088da
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — extmul_high_i16x8_u: Wasm SIMD arithmetic instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [mul: Wasm numeric instruction](WebAssembly-Reference-Numeric-mul--9211e922c5.md) · [WebAssembly SIMD-specific arithmetic instructions](WebAssembly-Reference-SIMD-arithmetic--ad8f08253e.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i16x8_u) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/extmul_high_i16x8_u/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/arithmetic/extmul_high_i16x8_u/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.extmul_high_i16x8_u`

## Reference text

The **`extmul_high_i16x8_u`** [SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic--ad8f08253e.md) takes lanes 4–7 of two unsigned [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) `i16x8` value interpretations, multiplies the values in the corresponding lanes, and outputs the result of those operations into an `i32x4` value interpretation.

[MDN InteractiveExample — Wat Demo: extmul_high_i16x8_u](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i16x8_u)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    v128.const i16x8 3 3 3 3 6 6 6 6
    v128.const i16x8 2 2 2 2 4 4 4 4

    i32x4.extmul_high_i16x8_u
    i32x4.extract_lane 3
    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

In the above example, lanes 4–7 of the two `i16x8` input values are multiplied together and the products output as an `i32x4`. Lane `4` of the first input is multiplied by lane `4` of the second input, and the product becomes lane `0` of the output, and so on. As a result, each lane of the output contains the value `24` (`6 * 4`).

The `extmul_high_i16x8_u` instruction is a more performant equivalent to passing the results of two [`extend_high_i16x8_u`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/extend_high_i16x8_u) instructions into a [`mul`](WebAssembly-Reference-Numeric-mul--9211e922c5.md) instruction.

In other words:

```wat
(i32x4.extmul_high_i16x8_u
  (input1)
  (input2)
)
```

is equivalent to

```wat
(i32x4.mul
  (i32x4.extend_high_i16x8_u
    (input1)
  )
  (i32x4.extend_high_i16x8_u
    (input2)
  )
)
```

## Syntax

```plain
i32x4.extmul_high_i16x8_u
```

- `i32x4.extmul_high_i16x8_u`
  - : The `i32x4.extmul_high_i16x8_u` instruction.

### Type

```plain
[input1, input2] -> [output]
```

- `input1`
  - : The first input `v128` `i16x8` value interpretation.
- `input2`
  - : The second input `v128` `i16x8` value interpretation.
- `output`
  - : The output `v128` `i32x4` value interpretation.

### Binary encoding

| Instruction                 | Binary format  | Example text => binary                          |
| --------------------------- | -------------- | ----------------------------------------------- |
| `i32x4.extmul_high_i16x8_u` | `0xfd 191:u32` | `i32x4.extmul_high_i16x8_u` => `0xfd 0xbf 0x01` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i16x8_u)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/arithmetic/extmul_high_i16x8_u)
