---
title: MDN — WebAssembly SIMD-specific bitwise instructions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 05bbf39052812265493aa0f367f74148b44969b66906b29104dcd68216cad08b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 266
---

# MDN — WebAssembly SIMD-specific bitwise instructions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [andnot: Wasm SIMD bitwise instruction](WebAssembly-Reference-SIMD-bitwise-andnot--91a22d11f9.md) · [bitmask: Wasm SIMD bitwise instruction](WebAssembly-Reference-SIMD-bitwise-bitmask--c9264df6f4.md) · [bitselect: Wasm SIMD bitwise instruction](WebAssembly-Reference-SIMD-bitwise-bitselect--4ee7bcf52a.md) · [not: Wasm SIMD bitwise instruction](WebAssembly-Reference-SIMD-bitwise-not--7fd06f1b67.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/bitwise/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/bitwise/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

WebAssembly SIMD-specific bitwise instructions.

## Bitwise logic

- [`all_true`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/all_true)
  - : Tests whether all lanes of a `v128` input value are non-zero.
- [`andnot`](WebAssembly-Reference-SIMD-bitwise-andnot--91a22d11f9.md)
  - : Takes two [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) input values. It performs a bitwise AND on the first value and a second value equal to the result of performing a bitwise NOT on each byte of the second original value. It returns a new `v128` value containing the result.
- [`any_true`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/bitwise/any_true)
  - : Tests whether a `v128` input value contains any non-zero bits.
- [`bitmask`](WebAssembly-Reference-SIMD-bitwise-bitmask--c9264df6f4.md)
  - : Inspects the **most significant bit** (MSB) — bit 7 — of each byte of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretation. This is the sign bit if the value is treated as signed. The instruction's output value is equal to all of those bits collected into a single `i32`.
- [`bitselect`](WebAssembly-Reference-SIMD-bitwise-bitselect--4ee7bcf52a.md)
  - : Takes three [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) values as inputs — two inputs and a mask value — and returns a new `v128` value with each byte calculated using the formula `output = (input1 AND mask) OR (input2 AND NOT mask)`.
- [`not`](WebAssembly-Reference-SIMD-bitwise-not--7fd06f1b67.md)
  - : Performs a bitwise NOT on each byte of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value and returns a new `v128` value containing the result.

## See also

- [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md)
