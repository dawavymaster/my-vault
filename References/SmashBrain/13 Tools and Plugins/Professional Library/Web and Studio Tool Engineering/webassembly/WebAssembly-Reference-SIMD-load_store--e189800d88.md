---
title: MDN — WebAssembly SIMD load/store instructions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 25cf995019ff1273bf1df5d8266f746646291ecb68419982693ac460483afa8e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 672
---

# MDN — WebAssembly SIMD load/store instructions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [load: Wasm SIMD load/store instruction](WebAssembly-Reference-SIMD-load_store-load--f9f9b7a6ba.md) · [load16_lane: Wasm SIMD load/store instruction](WebAssembly-Reference-SIMD-load_store-load16_lane--f939885974.md) · [load16_splat: Wasm SIMD load/store instruction](WebAssembly-Reference-SIMD-load_store-load16_splat--3ec261fd08.md) · [load16x4_s: Wasm SIMD load/store instruction](WebAssembly-Reference-SIMD-load_store-load16x4_s--8fd8942094.md) · [load16x4_u: Wasm SIMD load/store instruction](WebAssembly-Reference-SIMD-load_store-load16x4_u--991b2e3ec1.md) · [load32_lane: Wasm SIMD load/store instruction](WebAssembly-Reference-SIMD-load_store-load32_lane--d5e9aaede8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/load_store) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/load_store/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/load_store/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

WebAssembly SIMD load/store instructions.

## Load and load lane

- [`load`](WebAssembly-Reference-SIMD-load_store-load--f9f9b7a6ba.md)
  - : Loads all lanes of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretation with values from a given memory address.
- [`load8_lane`](WebAssembly-Reference-SIMD-load_store-load8_lane--0f854bfb3b.md)
  - : Loads a single value from a given memory address into the specified lane of a `v128` `i8x16` value interpretation.
- [`load16_lane`](WebAssembly-Reference-SIMD-load_store-load16_lane--f939885974.md)
  - : Loads a single value from a given memory address into the specified lane of a `v128` `i16x8` value interpretation.
- [`load32_lane`](WebAssembly-Reference-SIMD-load_store-load32_lane--d5e9aaede8.md)
  - : Loads a single value from a given memory address into the specified lane of a `v128` `i32x4` value interpretation.
- [`load64_lane`](WebAssembly-Reference-SIMD-load_store-load64_lane--72c8c9b3aa.md)
  - : Loads a single value from a given memory address into the specified lane of a `v128` `i64x2` value interpretation.

## Load and extend

- [`load8x8_s`](WebAssembly-Reference-SIMD-load_store-load8x8_s--5d35308281.md)
  - : Loads eight 8-bit integers from a given memory address and sign extends each one to a 16-bit lane, outputting a `v128` `i16x8` value interpretation.
- [`load8x8_u`](WebAssembly-Reference-SIMD-load_store-load8x8_u--f0ad2478b8.md)
  - : Loads eight 8-bit integers from a given memory address and zero extends each one to a 16-bit lane, outputting a `v128` `i16x8` value interpretation.
- [`load16x4_s`](WebAssembly-Reference-SIMD-load_store-load16x4_s--8fd8942094.md)
  - : Loads four 16-bit integers from a given memory address and sign extends each one to a 32-bit lane, outputting a `v128` `i32x4` value interpretation.
- [`load16x4_u`](WebAssembly-Reference-SIMD-load_store-load16x4_u--991b2e3ec1.md)
  - : Loads four 16-bit integers from a given memory address and zero extends each one to a 32-bit lane, outputting a `v128` `i32x4` value interpretation.
- [`load32x2_s`](WebAssembly-Reference-SIMD-load_store-load32x2_s--13c6e85623.md)
  - : Loads two 32-bit integers from a given memory address and sign extends each one to a 64-bit lane, outputting a `v128` `i64x2` value interpretation.
- [`load32x2_u`](WebAssembly-Reference-SIMD-load_store-load32x2_u--ffec02a8a5.md)
  - : Loads two 32-bit integers from a given memory address and zero extends each one to a 64-bit lane, outputting a `v128` `i64x2` value interpretation.

## Load and splat

- [`load8_splat`](WebAssembly-Reference-SIMD-load_store-load8_splat--2da81e0bd1.md)
  - : Loads a single value from a given memory address into all lanes of a `v128` `i8x16` value interpretation.
- [`load16_splat`](WebAssembly-Reference-SIMD-load_store-load16_splat--3ec261fd08.md)
  - : Loads a single value from a given memory address into all lanes of a `v128` `i16x8` value interpretation.
- [`load32_splat`](WebAssembly-Reference-SIMD-load_store-load32_splat--d4d50a08d6.md)
  - : Loads a single value from a given memory address into all lanes of a `v128` `i32x4` value interpretation.
- [`load64_splat`](WebAssembly-Reference-SIMD-load_store-load64_splat--00ba070776.md)
  - : Loads a single value from a given memory address into all lanes of a `v128` `i64x2` value interpretation.

## Load and zero-pad

- [`load32_zero`](WebAssembly-Reference-SIMD-load_store-load32_zero--0ca6ea4487.md)
  - : Loads a single value from a given memory address into the first lane of a `v128` `i32x4` value interpretation, and initializes the other lanes to `0`.
- [`load64_zero`](WebAssembly-Reference-SIMD-load_store-load64_zero--7bcb8dfbb6.md)
  - : Loads a single value from a given memory address into the first lane of a `v128` `i64x2` value interpretation, and initializes the other lane to `0`.

## Store and store lane

- [`store`](WebAssembly-Reference-SIMD-load_store-store--bdd6a3b4f1.md)
  - : Stores all lanes of a `v128` value interpretation at a given memory address.
- [`store8_lane`](WebAssembly-Reference-SIMD-load_store-store8_lane--c2d0f3c6da.md)
  - : Stores a specified lane of a `v128` `i8x16` value interpretation at a given memory address.
- [`store16_lane`](WebAssembly-Reference-SIMD-load_store-store16_lane--e4a44dbbd6.md)
  - : Stores a specified lane of a `v128` `i16x8` value interpretation at a given memory address.
- [`store32_lane`](WebAssembly-Reference-SIMD-load_store-store32_lane--3cb60d0fd0.md)
  - : Stores a specified lane of a `v128` `i32x4` value interpretation at a given memory address.
- [`store64_lane`](WebAssembly-Reference-SIMD-load_store-store64_lane--8f113dceb1.md)
  - : Stores a specified lane of a `v128` `i64x2` value interpretation at a given memory address.
