---
title: 'MDN — f64: Wasm value type'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/f64
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8b6336d3016c66683625feec4c7deb245a0f9a9c3c98d38ac1ed2d21a6996bcc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
---

# MDN — f64: Wasm value type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [WebAssembly memory instructions](WebAssembly-Reference-Memory--7200731cf8.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [add: Wasm numeric instruction](WebAssembly-Reference-Numeric-add--573812512a.md) · [mul: Wasm numeric instruction](WebAssembly-Reference-Numeric-mul--9211e922c5.md) · [f32: Wasm value type](WebAssembly-Reference-Value_types-f32--eab7702fd7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/f64) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/f64/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/f64/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.types.f64`

## Reference text

The **`f64`** value type holds a 64-bit double-precision floating-point value.

## Syntax

```wat
;; Function returning an f64 constant
(func (result f64)
  f64.const 3.141592653589793)

;; f64 parameter and local
(func (param $p f64) (local $tmp f64)
  ;; ...
)

;; Mutable f64 global
(global $ratio (mut f64) (f64.const 1.0))
```

## Description

`f64` values follow the [IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) binary64 (double-precision) format: one sign bit, eleven exponent bits, and fifty-two significand bits. They cover roughly fifteen to seventeen decimal digits of precision over the range ±1.8 × 10³⁰⁸, plus the special values ±0, ±∞, and NaN.

Arithmetic instructions ([`f64.add`](WebAssembly-Reference-Numeric-add--573812512a.md), [`f64.mul`](WebAssembly-Reference-Numeric-mul--9211e922c5.md), and so on) follow IEEE 754 round-to-nearest-ties-to-even semantics. The exact bit pattern of a NaN produced by arithmetic is non-deterministic, so do not rely on specific NaN payloads being the same across implementations or architectures.

`f64` is _transparent_: its bit pattern is observable, and `f64` values may be stored in [linear memory](WebAssembly-Reference-Memory--7200731cf8.md). `f64.reinterpret_i64` and its inverse let you move bits between `f64` and `i64` without conversion.

### JavaScript boundary

`f64` matches the representation of JavaScript [`Number`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) exactly, so values cross the boundary without loss of precision (with the one exception that JavaScript has only a single NaN value).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/f64)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/f64)

## See also

- [`f32`](WebAssembly-Reference-Value_types-f32--eab7702fd7.md)
- [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md), [`i64`](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)
- [Numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md)
