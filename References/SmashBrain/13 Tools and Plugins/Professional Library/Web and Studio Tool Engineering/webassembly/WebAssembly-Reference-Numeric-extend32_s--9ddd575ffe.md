---
title: 'MDN — extend32_s: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/extend32_s
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a34aae8845893ed44f6e6dac29ec98cd4da656d273734ce3ef7b8cbb20e58df6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 285
---

# MDN — extend32_s: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [extend16_s: Wasm numeric instruction](WebAssembly-Reference-Numeric-extend16_s--316d1a56b1.md) · [extend8_s: Wasm numeric instruction](WebAssembly-Reference-Numeric-extend8_s--62f0ed4935.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/extend32_s) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/extend32_s/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/extend32_s/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.extend32_s`

## Reference text

The **`extend32_s`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md) [sign-extends](#description) the low 32 bits of a 64-bit integer to propagate its sign throughout the entire value.

[MDN InteractiveExample — Wat Demo: extend32_s](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/extend32_s)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i64)))
  (func $main

    i64.const 0xffffffff
    i64.extend32_s
    call $log

  )
  (start $main)
)
```

```js interactive-example
const url = "{%wasm-url%}";
await WebAssembly.instantiateStreaming(fetch(url), { console });
```

In this example, `i64.const 0xffffffff` pushes the value `0xffffffff` (`4294967295`) onto the stack. This value represents `-1` when read as a signed 32-bit number; `i64.extend32_s` sign-extends it to `0xffffffffffffffff` — which is `-1` represented as a full 64-bit signed integer.

## WAT syntax

```plain
i64.extend32_s
```

- `i64.extend32_s`
  - : The `i64.extend32_s` instruction.

### Immediates

None.

### Operand stack

```plain
[input: i64] -> [output: i64]
```

- `input`
  - : The input `i64` integer.
- `output`
  - : The output `i64` integer.

### Binary encoding

| Instruction      | Binary format | Example text => binary     |
| ---------------- | ------------- | -------------------------- |
| `i64.extend32_s` | `0xc4`        | `i64.extend32_s` => `0xc4` |

## Description

Sign extension is useful because Wasm integers are a fixed width (32- or 64-bit), but you often want to work with smaller values — like an i8, i16, or i32 — stored inside them. If you zero-pad a negative small value to fill the rest of the bits, you get the wrong number: the bit pattern that means `-1` represented as a 32-bit value, for example, no longer represents `-1` once you've zero-padded it to 64 bits.

The `extend32_s` instruction fixes this by taking the low 32 bits of the value, treating them as a signed 32-bit integer, and copying the sign bit (bit 31) up through all the remaining bits of the `i64`.

This is useful whenever you've loaded or produced a 32-bit value (say, from a four-byte value in memory) and need to use it correctly in arithmetic at the full 64-bit width.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/extend32_s)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/extend32_s)

## See also

- [`extend8_s`](WebAssembly-Reference-Numeric-extend8_s--62f0ed4935.md)
- [`extend16_s`](WebAssembly-Reference-Numeric-extend16_s--316d1a56b1.md)
