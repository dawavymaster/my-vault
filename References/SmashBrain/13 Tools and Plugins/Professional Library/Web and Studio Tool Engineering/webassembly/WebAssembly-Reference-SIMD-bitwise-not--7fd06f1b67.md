---
title: 'MDN — not: Wasm SIMD bitwise instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/not
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a79270713f3f575b3f033a3df287b793645d25f75fce16c807638c688b3e560f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — not: Wasm SIMD bitwise instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly SIMD-specific bitwise instructions](WebAssembly-Reference-SIMD-bitwise--bde06699cd.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/not) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/bitwise/not/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/bitwise/not/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.not`

## Reference text

The **`not`** [SIMD bitwise instruction](WebAssembly-Reference-SIMD-bitwise--bde06699cd.md) performs a bitwise NOT on each byte of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value and returns a new `v128` value containing the result.

[MDN InteractiveExample — Wat Demo: not](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/not)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    v128.const i16x8 10 23 56 15 25 29 92 45
    v128.not

    i8x16.extract_lane_u 15
    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

In the above example, the `i16x8 10 23 56 15 25 29 92 45` value is stored as a series of 16 hex values in the `v128`:

```plain
Byte index     0  1  2  3  4  5  6  7  8  9  10 11 12 13 14 15
Hex value      0A 00 17 00 38 00 0F 00 19 00 1D 00 5C 00 2D 00
```

When running `v128.not` on the value, each value has a bitwise NOT performed on it, meaning that each byte `b` becomes `0xFF - b`:

```plain
Byte index     0  1  2  3  4  5  6  7  8  9  10 11 12 13 14 15
Hex value      0A 00 17 00 38 00 0F 00 19 00 1D 00 5C 00 2D 00
Hex after NOT  F5 FF E8 FF C7 FF F0 FF E6 FF E2 FF A3 FF D2 FF
```

The resulting output `v128` value is a `i8x16`, therefore `i8x16.extract_lane_u 15` outputs the value in the last lane. This is equal to `255` (`0xff`), which is the bitwise NOT of `00` (`0x00`).

In other words:

```plain
    0 0 0 0 0 0 0 0
NOT 1 1 1 1 1 1 1 1
```

## Syntax

```plain
v128.not
```

- `v128.not`
  - : The `v128.not` instruction.

### Type

```plain
[input] -> [output]
```

- `input`
  - : The input `v128` value interpretation.
- `output`
  - : The output `v128` value interpretation.

### Binary encoding

| Instruction | Binary format | Example text => binary    |
| ----------- | ------------- | ------------------------- |
| `v128.not`  | `0xfd 77:u32` | `v128.not` => `0xfd 0x4d` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/not)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/not)
