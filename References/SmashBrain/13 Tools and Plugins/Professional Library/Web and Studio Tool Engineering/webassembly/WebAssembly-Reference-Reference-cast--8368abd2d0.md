---
title: 'MDN — cast: Wasm reference instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/cast
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7037270ec3a989cbf7076e13a829c63a0e4456203e93691da68669a5e21ef619
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 332
---

# MDN — cast: Wasm reference instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly reference instructions](WebAssembly-Reference-Reference--1bc01482a8.md) · [as_non_null: Wasm reference instruction](WebAssembly-Reference-Reference-as_non_null--e516460abc.md) · [test: Wasm reference instruction](WebAssembly-Reference-Reference-test--f6e172824f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/cast) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/cast/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/cast/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.ref_cast`

## Reference text

The **`ref.cast`** [reference instruction](WebAssembly-Reference-Reference--1bc01482a8.md) casts a reference to a given reference type, trapping if the cast fails.

[MDN InteractiveExample — Wat Demo: ref.cast](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/cast)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (type $point (struct (field $x i32) (field $y i32)))

  (func $main
    (local $value anyref)
    (local.set $value (struct.new $point (i32.const 3) (i32.const 4)))

    ;; An anyref doesn't give access to struct fields,
    ;; so cast it to (ref $point) first
    (call $log
      (struct.get $point $x
        (ref.cast (ref $point) (local.get $value))
      )
    ) ;; log 3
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
ref.cast ref_type
```

- `ref.cast`
  - : The `ref.cast` instruction.

### Immediates

- `ref_type`
  - : The reference type to cast to, for example `(ref $my_struct_type)`, `(ref null $my_struct_type)` or `(ref i31)`.

### Operand stack

```plain
[input:input_type] -> [output:ref_type]
```

- `input`
  - : The reference to cast. Its type must be in the same [type hierarchy](https://webassembly.github.io/spec/core/bikeshed/#heap-types%E2%91%A0) as `ref_type`. Wasm reference types form separate hierarchies: `anyref` (which covers structs, arrays and `i31ref`), `funcref`, `externref` and `exnref`. For example, you can cast an `anyref` to a struct type, but you can't cast a `funcref` to one.
- `output`
  - : The same reference, typed as `ref_type`.

### Traps

If the operand's runtime type doesn't match the target reference type, the instruction traps. A null operand also traps unless the target type is nullable.

### Binary encoding

| Instruction              | Binary format              | Example text => binary                        |
| ------------------------ | -------------------------- | --------------------------------------------- |
| `ref.cast (ref ht)`      | `0xfb 22:u32 ht:heap_type` | `ref.cast (ref i31)` => `0xfb 0x16 0x6c`      |
| `ref.cast (ref null ht)` | `0xfb 23:u32 ht:heap_type` | `ref.cast (ref null i31)` => `0xfb 0x17 0x6c` |

## Description

The `ref.cast` instruction checks the runtime type of a reference and, if it matches `ref_type`, gives it that more specific static type. This is needed to use instructions that require a specific type, for example reading a struct field from a value whose static type is `anyref`.

If the reference doesn't match `ref_type`, `ref.cast` traps. When Wasm code is called from JavaScript, a trap is reported as a [`WebAssembly.RuntimeError`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/RuntimeError) exception.

If `ref_type` is nullable, for example `(ref null $point)`, a null reference passes the cast. If `ref_type` is non-nullable, casting a null reference traps.

To check whether a reference matches a type without trapping, use [`ref.test`](WebAssembly-Reference-Reference-test--f6e172824f.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/cast)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/cast)

## See also

- [`ref.test`](WebAssembly-Reference-Reference-test--f6e172824f.md)
- [`ref.as_non_null`](WebAssembly-Reference-Reference-as_non_null--e516460abc.md)
