---
title: 'MDN — null: Wasm reference instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/null
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1a52d2f4de4f2411460866e42daef5356243d7164347c2dc62013f0c305f1827
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 292
---

# MDN — null: Wasm reference instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [null](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) · [elem: Wasm definition](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) · [global: Wasm definition](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) · [WebAssembly reference instructions](WebAssembly-Reference-Reference--1bc01482a8.md) · [as_non_null: Wasm reference instruction](WebAssembly-Reference-Reference-as_non_null--e516460abc.md) · [is_null: Wasm reference instruction](WebAssembly-Reference-Reference-is_null--3b75461462.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/null) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/null/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/null/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.ref_null`

## Reference text

The **`ref.null`** [reference instruction](WebAssembly-Reference-Reference--1bc01482a8.md) creates a null reference of a given heap type.

[MDN InteractiveExample — Wat Demo: ref.null](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/null)

```wat interactive-example
(module
  (import "console" "log" (func $log (param externref)))
  (func $main
    ref.null extern
    call $log ;; log a null externref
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
ref.null heap_type
```

- `ref.null`
  - : The `ref.null` instruction.

### Immediates

- `heap_type`
  - : The heap type of the null reference to create. This can be an abstract heap type such as `func`, `extern` or `any`, or the name or index of a type defined in the module, for example `$my_struct_type`.

### Operand stack

```plain
[] -> [output:(ref null heap_type)]
```

- `output`
  - : A null reference of type `(ref null heap_type)`. For example, `ref.null func` produces a null [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md), and `ref.null extern` produces a null [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md).

### Binary encoding

| Instruction | Binary format       | Example text => binary           |
| ----------- | ------------------- | -------------------------------- |
| `ref.null`  | `0xd0 ht:heap_type` | `ref.null extern` => `0xd0 0x6f` |

## Description

The `ref.null` instruction creates a reference that points to nothing. Null references are commonly used to initialize nullable reference-typed locals, globals, and table elements before a real reference is available, or to represent "no value" when calling functions that take a nullable reference.

Because `ref.null` is a constant instruction, it can be used in constant expressions, such as the initializer of a [`global`](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) or an item in an [`elem`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) segment.

When a null reference is passed to JavaScript, it is converted to [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md).

To check whether a reference is null, use [`ref.is_null`](WebAssembly-Reference-Reference-is_null--3b75461462.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/null)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/null)

## See also

- [`ref.is_null`](WebAssembly-Reference-Reference-is_null--3b75461462.md)
- [`ref.as_non_null`](WebAssembly-Reference-Reference-as_non_null--e516460abc.md)
- [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md)
- [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md)
