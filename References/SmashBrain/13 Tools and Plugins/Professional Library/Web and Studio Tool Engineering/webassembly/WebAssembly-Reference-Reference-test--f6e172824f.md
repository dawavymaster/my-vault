---
title: 'MDN — test: Wasm reference instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/test
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5c7d2de340324a4a4b9d688aafdaef7f2e2731dc3a2ab2e7870cd87d587de1a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 299
---

# MDN — test: Wasm reference instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly reference instructions](WebAssembly-Reference-Reference--1bc01482a8.md) · [cast: Wasm reference instruction](WebAssembly-Reference-Reference-cast--8368abd2d0.md) · [eq: Wasm reference instruction](WebAssembly-Reference-Reference-eq--d9d41d71c4.md) · [is_null: Wasm reference instruction](WebAssembly-Reference-Reference-is_null--3b75461462.md) · [i32: Wasm value type](WebAssembly-Reference-Value_types-i32--57445b0ec9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/test) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/test/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/test/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.ref_test`

## Reference text

The **`ref.test`** [reference instruction](WebAssembly-Reference-Reference--1bc01482a8.md) checks whether a reference matches a given reference type.

[MDN InteractiveExample — Wat Demo: ref.test](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/test)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (type $point (struct (field i32) (field i32)))

  (func $main
    (local $value anyref)
    (local.set $value (struct.new $point (i32.const 1) (i32.const 2)))

    (call $log (ref.test (ref $point) (local.get $value))) ;; log 1: it's a $point
    (call $log (ref.test (ref i31) (local.get $value))) ;; log 0: it isn't an i31

    (call $log (ref.test (ref $point) (ref.null any))) ;; log 0: null doesn't match (ref $point)
    (call $log (ref.test (ref null $point) (ref.null any))) ;; log 1: null matches (ref null $point)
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
ref.test ref_type
```

- `ref.test`
  - : The `ref.test` instruction.

### Immediates

- `ref_type`
  - : The reference type to test against, for example `(ref $my_struct_type)`, `(ref null $my_struct_type)` or `(ref i31)`.

### Operand stack

```plain
[input:input_type] -> [output:i32]
```

- `input`
  - : The reference to test. Its type must be in the same [type hierarchy](https://webassembly.github.io/spec/core/bikeshed/#heap-types%E2%91%A0) as `ref_type`. Wasm reference types form separate hierarchies: `anyref` (which covers structs, arrays and `i31ref`), `funcref`, `externref` and `exnref`. For example, you can test an `anyref` against a struct type, but you can't test a `funcref` against one.
- `output`
  - : An [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) that is `1` if `input` matches `ref_type`, or `0` otherwise.

### Binary encoding

| Instruction              | Binary format              | Example text => binary                        |
| ------------------------ | -------------------------- | --------------------------------------------- |
| `ref.test (ref ht)`      | `0xfb 20:u32 ht:heap_type` | `ref.test (ref i31)` => `0xfb 0x14 0x6c`      |
| `ref.test (ref null ht)` | `0xfb 21:u32 ht:heap_type` | `ref.test (ref null i31)` => `0xfb 0x15 0x6c` |

## Description

The `ref.test` instruction checks the runtime type of a reference. This is useful when a value has a general static type, such as `anyref`, but you need to know whether it is a specific type before working with it.

If `ref_type` is nullable, for example `(ref null $point)`, a null reference matches it and `ref.test` returns `1`. If `ref_type` is non-nullable, a null reference doesn't match and `ref.test` returns `0`.

`ref.test` never traps. To convert a reference to a more specific type once you know it matches, use [`ref.cast`](WebAssembly-Reference-Reference-cast--8368abd2d0.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/test)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/test)

## See also

- [`ref.cast`](WebAssembly-Reference-Reference-cast--8368abd2d0.md)
- [`ref.eq`](WebAssembly-Reference-Reference-eq--d9d41d71c4.md)
- [`ref.is_null`](WebAssembly-Reference-Reference-is_null--3b75461462.md)
