---
title: 'MDN — f32: Wasm value type'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/f32
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f751cb9df6a0b8ba14a15f528b700acaaf805044ca1c7b0268f55188faf9e73
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — f32: Wasm value type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [WebAssembly memory instructions](WebAssembly-Reference-Memory--7200731cf8.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [add: Wasm numeric instruction](WebAssembly-Reference-Numeric-add--573812512a.md) · [mul: Wasm numeric instruction](WebAssembly-Reference-Numeric-mul--9211e922c5.md) · [f64: Wasm value type](WebAssembly-Reference-Value_types-f64--789497b734.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/f32) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/f32/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/f32/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.types.f32`

## Reference text

The **`f32`** value type holds a 32-bit single-precision floating-point value.

## Syntax

```wat
;; Function returning an f32 constant
(func (result f32)
  f32.const 3.14)

;; f32 parameter and local
(func (param $p f32) (local $tmp f32)
  ;; ...
)

;; Mutable f32 global
(global $ratio (mut f32) (f32.const 1.0))
```

## Description

`f32` values follow the [IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) binary32 (single-precision) format: one sign bit, eight exponent bits, and twenty-three significand bits. They cover roughly seven decimal digits of precision over the range ±3.4 × 10³⁸, plus the special values ±0, ±∞, and NaN.

Arithmetic instructions ([`f32.add`](WebAssembly-Reference-Numeric-add--573812512a.md), [`f32.mul`](WebAssembly-Reference-Numeric-mul--9211e922c5.md), and so on) follow IEEE 754 round-to-nearest-ties-to-even semantics. The exact bit pattern of a NaN produced by arithmetic is non-deterministic, so do not rely on specific NaN payloads being the same across implementations or architectures.

`f32` is _transparent_: its bit pattern is observable, and `f32` values may be stored in [linear memory](WebAssembly-Reference-Memory--7200731cf8.md). `f32.reinterpret_i32` and its inverse let you move bits between `f32` and `i32` without conversion.

### JavaScript boundary

`f32` values cross the JavaScript boundary as JavaScript [`Number`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) values. Values from JavaScript are rounded to the nearest representable `f32`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/f32)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/f32)

## See also

- [`f64`](WebAssembly-Reference-Value_types-f64--789497b734.md)
- [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md), [`i64`](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)
- [Numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md)
