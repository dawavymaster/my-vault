---
title: 'MDN — i64: Wasm value type'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/i64
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6a119114e33a73196683aa0b547fbcaa6c06c31e29a88370a120063aa50d1866
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 247
---

# MDN — i64: Wasm value type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BigInt](../web-javascript/Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [WebAssembly memory instructions](WebAssembly-Reference-Memory--7200731cf8.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [f32: Wasm value type](WebAssembly-Reference-Value_types-f32--eab7702fd7.md) · [f64: Wasm value type](WebAssembly-Reference-Value_types-f64--789497b734.md) · [i32: Wasm value type](WebAssembly-Reference-Value_types-i32--57445b0ec9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/i64) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/i64/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/i64/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.types.i64`

## Reference text

The **`i64`** value type holds a 64-bit integer.

## Syntax

```wat
;; Function returning an i64 constant
(func (result i64)
  i64.const 9000000000
)

;; i64 parameter and local
(func (param $p i64) (local $tmp i64)
  ;; ...
)

;; Mutable i64 global
(global $count (mut i64) (i64.const 0))
```

## Description

`i64` values are 64 bits wide and are not inherently signed or unsigned. Each instruction chooses its interpretation: signed variants such as `i64.div_s` treat operands as two's-complement, whereas unsigned variants such as `i64.div_u` do not. Operations whose result is unaffected by signedness, such as addition, subtraction, multiplication, and bitwise operations, have a single instruction.

`i64` is _transparent_: its bit pattern is observable, and `i64` values may be stored in [linear memory](WebAssembly-Reference-Memory--7200731cf8.md).

### `i64` integration with JavaScript BigInt

JavaScript's `Number` type cannot losslessly represent the full `i64` range, therefore `i64` values are converted to [`BigInt`](../web-javascript/Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) values (and vice versa) when they cross the JavaScript boundary; for example, when exporting or importing functions involving `i64` parameters or return values.

When exporting a Wasm function with the signature: `[i64] -> [i64]`, the parameter has to be expressed as a `BigInt` value:

```js
const result = wasmInstance.exports.myFunc(42n);
console.log(result); // also a BigInt
```

An `i64` return value becomes a `BigInt` in JavaScript automatically.

When moving from JavaScript over to Wasm, a `BigInt` passed as an `i64` argument is truncated to 64 bits, wrapped modulo 2⁶⁴. Passing a plain `Number` where an `i64` is expected throws a `TypeError`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/i64)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/i64)

## See also

- [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md)
- [`f32`](WebAssembly-Reference-Value_types-f32--eab7702fd7.md), [`f64`](WebAssembly-Reference-Value_types-f64--789497b734.md)
- [Numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md)
