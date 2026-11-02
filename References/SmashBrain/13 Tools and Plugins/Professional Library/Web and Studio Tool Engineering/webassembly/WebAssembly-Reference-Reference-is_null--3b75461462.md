---
title: 'MDN — is_null: Wasm reference instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/is_null
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cd3a3007fee2d9cfc610ff04ddbf5729d77f686a20a97cc1835d43c16ef58a19
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 228
---

# MDN — is_null: Wasm reference instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly reference instructions](WebAssembly-Reference-Reference--1bc01482a8.md) · [as_non_null: Wasm reference instruction](WebAssembly-Reference-Reference-as_non_null--e516460abc.md) · [eq: Wasm reference instruction](WebAssembly-Reference-Reference-eq--d9d41d71c4.md) · [null: Wasm reference instruction](WebAssembly-Reference-Reference-null--569194abb3.md) · [externref: Wasm value type](WebAssembly-Reference-Value_types-externref--5564a9a979.md) · [funcref: Wasm value type](WebAssembly-Reference-Value_types-funcref--334a525042.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/is_null) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/is_null/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/is_null/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.ref_is_null`

## Reference text

The **`ref.is_null`** [reference instruction](WebAssembly-Reference-Reference--1bc01482a8.md) checks whether a reference is null.

[MDN InteractiveExample — Wat Demo: ref.is_null](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/is_null)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $f)
  (elem declare func $f)
  (func $main
    ref.null func
    ref.is_null
    call $log ;; log 1: the reference is null

    ref.func $f
    ref.is_null
    call $log ;; log 0: the reference isn't null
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
ref.is_null
```

- `ref.is_null`
  - : The `ref.is_null` instruction.

### Immediates

None.

### Operand stack

```plain
[input:(ref null heap_type)] -> [output:i32]
```

- `input`
  - : The reference to check. This can be a reference of any nullable reference type, for example a [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md) or an [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md).
- `output`
  - : An [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) that is `1` if `input` is null, or `0` otherwise.

### Binary encoding

| Instruction   | Binary format | Example text => binary  |
| ------------- | ------------- | ----------------------- |
| `ref.is_null` | `0xd1`        | `ref.is_null` => `0xd1` |

## Description

The `ref.is_null` instruction pops a reference off the stack and pushes `1` if it is null, or `0` if it isn't. It is typically used to check whether a nullable local, global or table element has been given a value yet, before using it with an instruction that would trap on a null reference.

To create a null reference, use [`ref.null`](WebAssembly-Reference-Reference-null--569194abb3.md). To convert a nullable reference into a non-nullable one, trapping if it is null, use [`ref.as_non_null`](WebAssembly-Reference-Reference-as_non_null--e516460abc.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/is_null)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/is_null)

## See also

- [`ref.null`](WebAssembly-Reference-Reference-null--569194abb3.md)
- [`ref.as_non_null`](WebAssembly-Reference-Reference-as_non_null--e516460abc.md)
- [`ref.eq`](WebAssembly-Reference-Reference-eq--d9d41d71c4.md)
