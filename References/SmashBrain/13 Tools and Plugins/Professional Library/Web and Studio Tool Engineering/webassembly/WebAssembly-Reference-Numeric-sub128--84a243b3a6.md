---
title: 'MDN — sub128: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/sub128
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c38f93e060b8c58f3a71033498a852df5444de88f2101b6dc36090712ec37b46
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 270
upstream_status:
- experimental
---

# MDN — sub128: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [add128: Wasm numeric instruction](WebAssembly-Reference-Numeric-add128--6fb1cd227b.md) · [mul_wide_s: Wasm numeric instruction](WebAssembly-Reference-Numeric-mul_wide_s--c96a94e55c.md) · [mul_wide_u: Wasm numeric instruction](WebAssembly-Reference-Numeric-mul_wide_u--2142952a69.md) · [i64: Wasm value type](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/sub128) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/sub128/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/sub128/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.sub128`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/sub128)

The **`sub128`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md) subtracts one 128-bit integer — represented by two 64-bit integers — from another to produce a 128-bit result represented by two 64-bit integers.

[MDN InteractiveExample — Wat Demo: sub128](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/sub128)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i64)))
  (func $main

    i64.const 123456789012345
    i64.const 123456789070
    i64.const 98765432101
    i64.const 9876543210123
    i64.sub128
    call $log ;; log high 64 bits
    call $log ;; log low 64 bits
  )
  (start $main)
)
```

```js interactive-example
const url = "{%wasm-url%}";
await WebAssembly.instantiateStreaming(fetch(url), { console });
```

## WAT syntax

```plain
i64.sub128
```

- `i64.sub128`
  - : The `i64.sub128` instruction.

### Immediates

None.

### Operand stack

```plain
[low_left_input:i64 high_left_input:i64 low_right_input:i64 high_right_input:i64] -> [low_output:i64 high_output:i64]
```

- `low_left_input`
  - : An [`i64`](WebAssembly-Reference-Value_types-i64--cd0f83d894.md) representing the low 64 bits of the left-hand-side 128-bit integer.
- `high_left_input`
  - : An `i64` representing the high 64 bits of the left-hand-side 128-bit integer.
- `low_right_input`
  - : An `i64` representing the low 64 bits of the right-hand-side 128-bit integer.
- `high_right_input`
  - : An `i64` representing the high 64 bits of the right-hand-side 128-bit integer.
- `low_output`
  - : An `i64` representing the low 64 bits of the result.
- `high_output`
  - : An `i64` representing the high 64 bits of the result.

### Binary encoding

| Instruction  | Binary format | Example text => binary      |
| ------------ | ------------- | --------------------------- |
| `i64.sub128` | `0xfc 20:u32` | `i64.sub128` => `0xfc 0x14` |

## Description

The `sub128` instruction subtracts one 128-bit integer, represented by two `i64` values, from another to produce a 128-bit result represented by two `i64` values.

This is one of the **wide arithmetic** operations, which are useful in situations where larger-than-64-bit numbers are being used in source languages with Wasm as a compile target. One such example is cryptographic algorithms.

These methods allow engines to generate more performant machine code for these operations than is possible with `i64` arithmetic operations.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/sub128)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/sub128)

## See also

- [`add128`](WebAssembly-Reference-Numeric-add128--6fb1cd227b.md)
- [`mul_wide_s`](WebAssembly-Reference-Numeric-mul_wide_s--c96a94e55c.md)
- [`mul_wide_u`](WebAssembly-Reference-Numeric-mul_wide_u--2142952a69.md)
