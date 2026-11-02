---
title: 'MDN — trunc_f64_s: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc_f64_s
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff1c7488a333b1f906e9476adf64a20722c6fb271f8635c6a55492f22782490a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
---

# MDN — trunc_f64_s: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [trunc: Wasm numeric instruction](WebAssembly-Reference-Numeric-trunc--c870e39338.md) · [trunc_f32_s: Wasm numeric instruction](WebAssembly-Reference-Numeric-trunc_f32_s--7f1ca94a0b.md) · [trunc_f32_u: Wasm numeric instruction](WebAssembly-Reference-Numeric-trunc_f32_u--507016ba16.md) · [trunc_f64_u: Wasm numeric instruction](WebAssembly-Reference-Numeric-trunc_f64_u--9602ff218e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc_f64_s) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/trunc_f64_s/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/trunc_f64_s/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.trunc_f64_s`

## Reference text

The **`trunc_f64_s`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md) removes the fractional part of an `f64` value and outputs it as a signed integer.

This is a separate instruction, [`trunc`](WebAssembly-Reference-Numeric-trunc--c870e39338.md), which removes the fractional part of a float and outputs a float.

There are also other truncate integer conversion instructions:

- [`trunc_f32_s`](WebAssembly-Reference-Numeric-trunc_f32_s--7f1ca94a0b.md)
- [`trunc_f32_u`](WebAssembly-Reference-Numeric-trunc_f32_u--507016ba16.md)
- [`trunc_f64_u`](WebAssembly-Reference-Numeric-trunc_f64_u--9602ff218e.md)

[MDN InteractiveExample — Wat Demo: trunc_f64_s](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc_f64_s)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main

    f64.const 2300044.4 ;; load a number onto the stack
    i32.trunc_f64_s ;; discard decimal part and return signed integer
    call $log ;; log the result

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
value_type.trunc_f64_s
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `trunc_f64_s`:
    - `i32`
    - `i64`
- `trunc_f64_s`
  - : The `trunc_f64_s` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input] -> [output]
```

- `input`
  - : The input floating point number.
- `output`
  - : The output integer.

### Binary encoding

| Instruction       | Binary format | Example text => binary      |
| ----------------- | ------------- | --------------------------- |
| `i32.trunc_f64_s` | `0xaa`        | `i32.trunc_f64_s` => `0xaa` |
| `i64.trunc_f64_s` | `0xb0`        | `i64.trunc_f64_s` => `0xb0` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc_f64_s)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc_f64_s)

## See also

- [`trunc`](WebAssembly-Reference-Numeric-trunc--c870e39338.md)
- [`trunc_f32_s`](WebAssembly-Reference-Numeric-trunc_f32_s--7f1ca94a0b.md)
- [`trunc_f32_u`](WebAssembly-Reference-Numeric-trunc_f32_u--507016ba16.md)
- [`trunc_f64_u`](WebAssembly-Reference-Numeric-trunc_f64_u--9602ff218e.md)
