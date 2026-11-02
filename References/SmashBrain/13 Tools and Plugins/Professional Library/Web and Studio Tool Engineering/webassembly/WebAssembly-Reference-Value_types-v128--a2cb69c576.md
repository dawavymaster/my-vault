---
title: 'MDN — v128: Wasm value type'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/v128
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 976e51ea326b738504f0fd8750896fa57562ba54dc828ef58f20f9b385dacc8e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 373
---

# MDN — v128: Wasm value type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [const: Wasm numeric instruction](WebAssembly-Reference-Numeric-const--045aa1224a.md) · [floor: Wasm numeric instruction](WebAssembly-Reference-Numeric-floor--cf4ca132a0.md) · [WebAssembly SIMD load/store instructions](WebAssembly-Reference-SIMD-load_store--e189800d88.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/v128) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/v128/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/v128/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.types.v128`

## Reference text

The **`v128`** value type is a vector type representing 128-bits of packed integer or floating-point data. A `v128` value can be interpreted in several different ways by [SIMD instructions](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD).

[MDN InteractiveExample — Wat Demo: v128](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/v128)

```wat interactive-example
(module
  (import "console" "log" (func $log (param f32)))
  (func $main
    ;; load two SIMD values onto the stack
    (v128.const f32x4 0x9 0xa 0xb 0xc)
    (v128.const f32x4 0x10 0x11 0x12 0x13)

    f32x4.add ;; add the two values
    f32x4.extract_lane 0 ;; Extract a float value from the result
    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

## Syntax

```wat
;; Example of a v128-specific instruction
(v128.load32_splat align=2 (i32.const 0))

;; Example of general numeric instruction
(v128.const f32x4 0x10 0x11 0x12 0x13)

;; Example of an instruction working on
;; a specific v128 interpretation
i32x4.add
```

## Description

The `v128` type is used to define and manipulate SIMD (single instruction, multiple data) values in Wasm modules, which enable more efficient data processing by allowing single instructions to operate on multiple data points simultaneously.

A `v128` value represents 128-bits of packed integer or floating-point data, which can be interpreted in several different ways by SIMD instructions. Depending on what value structure you specify, the 128-bits of data will be portioned into multiple **lanes**, each one containing a separate value.

You can interpret a `v128` value as:

- `i8x16` : 16 8-bit integer values
- `i16x8` : 8 16-bit integer values
- `i32x4` : 4 32-bit integer values
- `i64x2` : 2 64-bit integer values
- `f32x4` : 4 32-bit float values
- `f64x2` : 2 64-bit float values

For example, the following uses the [`const`](WebAssembly-Reference-Numeric-const--045aa1224a.md) instruction to create an `f32x4` value that contains 4 32-bit float values — `65.4`, `780.9`, `1011.1`, and `3.0`.

```wat
v128.const f32x4 65.4 780.9 1011.1 3.0
```

We could then round all four values down to the nearest integer simultaneously using the [`floor`](WebAssembly-Reference-Numeric-floor--cf4ca132a0.md) instruction:

```wat
f32x4.floor
```

The previous instruction would output a value of `f32x4 65 780 1011 3`.

Note that SIMD lanes are zero-indexed. In the previous output value:

- Lane 0 contains `65`.
- Lane 1 contains `780`.
- Lane 2 contains `1011`.
- Lane 3 contains `3`.

Some instructions operate on the `v128` type itself:

- v128-specific instructions such as [`load`](WebAssembly-Reference-SIMD-load_store--e189800d88.md) instructions.
- General numeric instructions such as [`const`](WebAssembly-Reference-Numeric-const--045aa1224a.md).

Most of the SIMD instructions, however, operate on interpretations of the `v128` type. See the [SIMD instructions](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD) landing page for the full list.

> [!NOTE]
> Wasm SIMD values can only be used inside of Wasm modules. Attempting to use them outside (for example, by passing them into imported JavaScript functions as parameters) will result in an error.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/v128)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/v128)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md)
