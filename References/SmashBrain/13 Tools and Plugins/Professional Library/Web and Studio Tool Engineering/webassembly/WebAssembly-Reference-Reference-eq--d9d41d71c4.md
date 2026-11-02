---
title: 'MDN — eq: Wasm reference instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/eq
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 50272c31dd58ae161a2cce803b91ecab23450d6ec90e8b5103f38397fcce2ee9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 265
---

# MDN — eq: Wasm reference instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly reference instructions](WebAssembly-Reference-Reference--1bc01482a8.md) · [is_null: Wasm reference instruction](WebAssembly-Reference-Reference-is_null--3b75461462.md) · [test: Wasm reference instruction](WebAssembly-Reference-Reference-test--f6e172824f.md) · [externref: Wasm value type](WebAssembly-Reference-Value_types-externref--5564a9a979.md) · [funcref: Wasm value type](WebAssembly-Reference-Value_types-funcref--334a525042.md) · [i32: Wasm value type](WebAssembly-Reference-Value_types-i32--57445b0ec9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/eq) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/eq/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/eq/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.ref_eq`

## Reference text

The **`ref.eq`** [reference instruction](WebAssembly-Reference-Reference--1bc01482a8.md) checks whether two references are equal.

[MDN InteractiveExample — Wat Demo: ref.eq](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/eq)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (type $point (struct (field i32) (field i32)))

  (func $main
    (local $a (ref $point))
    (local $b (ref $point))
    (local.set $a (struct.new $point (i32.const 1) (i32.const 2)))
    (local.set $b (struct.new $point (i32.const 1) (i32.const 2)))

    (call $log (ref.eq (local.get $a) (local.get $a))) ;; log 1: same struct instance
    (call $log (ref.eq (local.get $a) (local.get $b))) ;; log 0: different struct instances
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
ref.eq
```

- `ref.eq`
  - : The `ref.eq` instruction.

### Immediates

None.

### Operand stack

```plain
[input1:eqref input2:eqref] -> [output:i32]
```

- `input1`
  - : The first reference to compare. This must be an `eqref` (`(ref null eq)`) or a subtype of it, such as a reference to a struct or array type, or an `i31ref`.
- `input2`
  - : The second reference to compare, with the same type requirements as `input1`.
- `output`
  - : An [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) that is `1` if both references are equal, or `0` otherwise.

### Binary encoding

| Instruction | Binary format | Example text => binary |
| ----------- | ------------- | ---------------------- |
| `ref.eq`    | `0xd3`        | `ref.eq` => `0xd3`     |

## Description

Struct and array references are compared by identity, not by their field values. In the example above, `$a` and `$b` are separate struct instances with the same field values, so comparing them returns `0`, while comparing `$a` with itself returns `1`.

Two null references are equal to each other. Two `i31ref` values are equal if they hold the same integer.

`ref.eq` can only compare references that are [subtypes of `eqref`](https://webassembly.github.io/spec/core/bikeshed/#heap-types%E2%91%A0). `eqref` covers references that can be compared for equality: `i31ref`, `structref`, `arrayref`, references to struct and array types defined in the module, and null references of those types. You can't use it to compare [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md) or [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md) values; a module that does so fails to validate.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/eq)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/eq)

## See also

- [`ref.is_null`](WebAssembly-Reference-Reference-is_null--3b75461462.md)
- [`ref.test`](WebAssembly-Reference-Reference-test--f6e172824f.md)
