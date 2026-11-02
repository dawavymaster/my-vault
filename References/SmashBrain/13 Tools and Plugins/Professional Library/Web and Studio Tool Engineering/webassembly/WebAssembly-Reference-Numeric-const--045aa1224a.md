---
title: 'MDN — const: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/const
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 84075626c4f10744da552b1421fe77dc995d1b56a0f622a6659bbae2c9dd372a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 216
---

# MDN — const: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/const) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/const/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/const/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.const`

## Reference text

The **`const`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md) is used to declare numbers.

[MDN InteractiveExample — Wat Demo: const](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/const)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main

    i32.const 10 ;; load a number onto the stack
    call $log ;; log the number

  )
  (start $main)
)
```

```js interactive-example
const url = "{%wasm-url%}";
await WebAssembly.instantiateStreaming(fetch(url), { console });
```

## Syntax

```plain
value_type.const
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `const`:
    - `i32`
    - `i64`
    - `f32`
    - `f64`
    - [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)
- `const`
  - : The `const` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[] -> [output]
```

- `output`
  - : The value being pushed onto the stack:
    - For a non-SIMD `value_type`, this will be a basic numeric value such as `3` or `3.5`.
    - For a [SIMD](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD) `value_type`, this will be a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) type followed by a SIMD value interpretation, for example `i32x4 0x9 0xa 0xb 0xc`.

### Binary encoding

| Instruction  | Binary format          | Example text => binary                                                                                                            |
| ------------ | ---------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `i32.const`  | `0x41 i:leb128`        | `i32.const 2` => `0x41 0x02`                                                                                                      |
| `i64.const`  | `0x42 i:leb128`        | `i64.const 1` => `0x42 0x01`                                                                                                      |
| `f32.const`  | `0x43 f:float32`       | `f32.const 2.5` => `0x43 0x00 0x00 0x20 0x40`                                                                                     |
| `f64.const`  | `0x44 f:float64`       | `f64.const 2.5` => `0x44 0x00 0x00 0x00 0x00 0x00 0x00 0x04 0x40`                                                                 |
| `v128.const` | `0xfd 0x0c (b:byte)¹⁶` | `v128.const i32x4 0x9 0xa 0xb 0xc` => `0xfd 0x0c 0x09 0x00 0x00 0x00 0x0a 0x00 0x00 0x00 0x0b 0x00 0x00 0x00 0x0c 0x00 0x00 0x00` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/const)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/const)
