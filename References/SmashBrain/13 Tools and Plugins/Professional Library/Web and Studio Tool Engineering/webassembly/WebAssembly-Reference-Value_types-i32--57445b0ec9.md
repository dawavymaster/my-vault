---
title: 'MDN — i32: Wasm value type'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/i32
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd2825cfb0b6fb900f34ae6df95473724db9bdd18794a449bbc519048b585be4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — i32: Wasm value type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [WebAssembly memory instructions](WebAssembly-Reference-Memory--7200731cf8.md) · [load: Wasm memory instruction](WebAssembly-Reference-Memory-load--1c552a078c.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [div: Wasm numeric instruction](WebAssembly-Reference-Numeric-div--19d06b9c5b.md) · [get: Wasm table instruction](WebAssembly-Reference-Table-get--2bb2616361.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/i32) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/i32/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/i32/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.types.i32`

## Reference text

The **`i32`** value type holds a 32-bit integer.

## Syntax

```wat
;; Function returning an i32 constant
(func (result i32)
  i32.const 42
)

;; i32 parameter and local
(func (param $p i32) (local $tmp i32)
  ;; ...
)

;; Mutable i32 global
(global $count (mut i32) (i32.const 0))
```

## Description

`i32` values are 32 bits wide and are not inherently signed or unsigned. The interpretation is chosen by each instruction: [`i32.div_s`](WebAssembly-Reference-Numeric-div--19d06b9c5b.md) for example treats its operands as two's-complement signed integers, while `i32.div_u` treats them as unsigned. Where the distinction does not affect the result, such as in addition, subtraction, multiplication, and bitwise operations, a single instruction handles both interpretations.

`i32` is the default address type for memory and table operations. Addresses, offsets, and sizes passed to instructions such as [`i32.load`](WebAssembly-Reference-Memory-load--1c552a078c.md) and [`table.get`](WebAssembly-Reference-Table-get--2bb2616361.md) are `i32` unless a module opts into a wider address type for the memory.

`i32` is _transparent_: its bit pattern is observable, and `i32` values may be stored in [linear memory](WebAssembly-Reference-Memory--7200731cf8.md).

### JavaScript boundary

At the JavaScript boundary, `i32` values cross as JavaScript [`Number`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) values. Out-of-range JavaScript numbers wrap modulo 2³².

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/i32)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/i32)

## See also

- [`i64`](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)
- [`f32`](WebAssembly-Reference-Value_types-f32--eab7702fd7.md), [`f64`](WebAssembly-Reference-Value_types-f64--789497b734.md)
- [Numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md)
