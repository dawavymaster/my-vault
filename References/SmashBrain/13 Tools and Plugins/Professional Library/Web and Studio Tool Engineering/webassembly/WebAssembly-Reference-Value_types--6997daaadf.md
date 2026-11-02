---
title: MDN — WebAssembly value types
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b6b0bbfdc1017cf76aab3e75dc6ce20de0bc60bd0e78dc27b6d2b35b69b22f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — WebAssembly value types

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [exnref: Wasm value type](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) · [externref: Wasm value type](WebAssembly-Reference-Value_types-externref--5564a9a979.md) · [f32: Wasm value type](WebAssembly-Reference-Value_types-f32--eab7702fd7.md) · [f64: Wasm value type](WebAssembly-Reference-Value_types-f64--789497b734.md) · [funcref: Wasm value type](WebAssembly-Reference-Value_types-funcref--334a525042.md) · [i32: Wasm value type](WebAssembly-Reference-Value_types-i32--57445b0ec9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

Value types classify the values used in computation.

- [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md)
  - : A 32-bit integer. Interpreted as signed or unsigned per instruction.
- [`i64`](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)
  - : A 64-bit integer. Interpreted as signed or unsigned per instruction.
- [`f32`](WebAssembly-Reference-Value_types-f32--eab7702fd7.md)
  - : A 32-bit single-precision floating-point value.
- [`f64`](WebAssembly-Reference-Value_types-f64--789497b734.md)
  - : A 64-bit double-precision floating-point value.
- [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)
  - : A 128-bit vector of packed integer or floating-point data, manipulated by [SIMD instructions](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD).
- [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md)
  - : A reference to a function defined in Wasm, allowing higher-order functions to be called across the Wasm and JavaScript language boundaries.
- [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md)
  - : Represents a thrown exception in a Wasm module, allowing it to be rethrown.
- [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md)
  - : A reference to a host value (for example a JavaScript object), opaque to Wasm code.
