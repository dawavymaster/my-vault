---
title: 'MDN — extend16_s: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/extend16_s
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4a190893d9a78d6c367c1e38a41bb76b313357f2f70b4d20ff0aa5ad0fd830b7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 333
---

# MDN — extend16_s: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [extend32_s: Wasm numeric instruction](WebAssembly-Reference-Numeric-extend32_s--9ddd575ffe.md) · [extend8_s: Wasm numeric instruction](WebAssembly-Reference-Numeric-extend8_s--62f0ed4935.md) · [i32: Wasm value type](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) · [i64: Wasm value type](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/extend16_s) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/extend16_s/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/extend16_s/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.extend16_s`

## Reference text

The **`extend16_s`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md) [sign-extends](#description) the low 16 bits of an integer to propagate its sign throughout the entire value.

[MDN InteractiveExample — Wat Demo: extend16_s](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/extend16_s)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main

    i32.const 0xffff
    i32.extend16_s
    call $log

  )
  (start $main)
)
```

```js interactive-example
const url = "{%wasm-url%}";
await WebAssembly.instantiateStreaming(fetch(url), { console });
```

In this example, `i32.const 0xffff` pushes the value `0xffff` (`65535`) onto the stack. This value represents `-1` when read as a signed 16-bit number; `i32.extend16_s` sign-extends it to `0xffffffff` — which is `-1` represented as a full 32-bit signed integer.

## WAT syntax

```plain
value_type.extend16_s
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `extend16_s`:
    - [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md)
    - [`i64`](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)
- `extend16_s`
  - : The `extend16_s` instruction. Must always be included after the `value_type` and a period (`.`).

### Immediates

None.

### Operand stack

```plain
[input: i32] -> [output: i32]
[input: i64] -> [output: i64]
```

- `input`
  - : The input `i32` or `i64` integer.
- `output`
  - : The output `i32` or `i64` integer.

### Binary encoding

| Instruction      | Binary format | Example text => binary     |
| ---------------- | ------------- | -------------------------- |
| `i32.extend16_s` | `0xc1`        | `i32.extend16_s` => `0xc1` |
| `i64.extend16_s` | `0xc3`        | `i64.extend16_s` => `0xc3` |

## Description

Sign extension is useful because Wasm integers are a fixed width (32- or 64-bit), but you often want to work with smaller values — like an i8 or i16 — stored inside them. If you zero-pad a negative small value to fill the rest of the bits, you get the wrong number: the bit pattern that means `-1` represented as a 16-bit value, for example, no longer represents `-1` once you've zero-padded it.

The `extend16_s` instruction fixes this by taking the low 16 bits of the value, treating them as a signed 16-bit integer, and copying the sign bit (bit 15) up through all the remaining bits of the `i32` or `i64`.

This is useful whenever you've loaded or produced a 16-bit value (say, from a two-byte value in memory) and need to use it correctly in arithmetic at the full 32- or 64-bit width.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/extend16_s)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/extend16_s)

## See also

- [`extend8_s`](WebAssembly-Reference-Numeric-extend8_s--62f0ed4935.md)
- [`extend32_s`](WebAssembly-Reference-Numeric-extend32_s--9ddd575ffe.md)
