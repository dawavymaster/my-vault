---
title: 'MDN — trunc_f64_u: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc_f64_u
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24f8f7a907b3be66379ccb72868fab57a7c1bd434c1849346733fc66b0b3a5c1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
---

# MDN — trunc_f64_u: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [trunc: Wasm numeric instruction](WebAssembly-Reference-Numeric-trunc--c870e39338.md) · [trunc_f32_s: Wasm numeric instruction](WebAssembly-Reference-Numeric-trunc_f32_s--7f1ca94a0b.md) · [trunc_f32_u: Wasm numeric instruction](WebAssembly-Reference-Numeric-trunc_f32_u--507016ba16.md) · [trunc_f64_s: Wasm numeric instruction](WebAssembly-Reference-Numeric-trunc_f64_s--d42f6754ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc_f64_u) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/trunc_f64_u/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/trunc_f64_u/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.trunc_f64_u`

## Reference text

The **`trunc_f64_u`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md) removes the fractional part of an `f64` value and outputs it as an unsigned integer.

This is a separate instruction, [`trunc`](WebAssembly-Reference-Numeric-trunc--c870e39338.md), which removes the fractional part of a float and outputs a float.

There are also other truncate integer conversion instructions:

- [`trunc_f32_s`](WebAssembly-Reference-Numeric-trunc_f32_s--7f1ca94a0b.md)
- [`trunc_f32_u`](WebAssembly-Reference-Numeric-trunc_f32_u--507016ba16.md)
- [`trunc_f64_s`](WebAssembly-Reference-Numeric-trunc_f64_s--d42f6754ed.md)

[MDN InteractiveExample — Wat Demo: trunc_f64_u](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc_f64_u)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main

    f64.const 2300044.4 ;; load a number onto the stack
    i32.trunc_f64_u ;; discard decimal part and return unsigned integer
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
value_type.trunc_f64_u
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `trunc_f64_u`:
    - `i32`
    - `i64`
- `trunc_f64_u`
  - : The `trunc_f64_u` instruction. Must always be included after the `value_type` and a period (`.`).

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
| `i32.trunc_f64_u` | `0xab`        | `i32.trunc_f64_u` => `0xab` |
| `i64.trunc_f64_u` | `0xb1`        | `i64.trunc_f64_u` => `0xb1` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc_f64_u)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc_f64_u)

## See also

- [`trunc`](WebAssembly-Reference-Numeric-trunc--c870e39338.md)
- [`trunc_f32_s`](WebAssembly-Reference-Numeric-trunc_f32_s--7f1ca94a0b.md)
- [`trunc_f32_u`](WebAssembly-Reference-Numeric-trunc_f32_u--507016ba16.md)
- [`trunc_f64_s`](WebAssembly-Reference-Numeric-trunc_f64_s--d42f6754ed.md)
